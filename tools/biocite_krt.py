#!/usr/bin/env python3
"""
BioCite STAR Methods Key Resources Table (KRT) & Protocol Checklist CLI
=======================================================================
Zero-dependency Python 3.9+ standard library tool with two subcommands:
  1. convert        : Format a BioCite CSV, generic reagent CSV/TSV, or local
                      protocol JSON into a Cell Press / STAR Methods Key
                      Resources Table (TSV or Markdown).
  2. list-protocols : Browse bundled offline protocol checklists under
                      protocols/*.json, or optionally query https://biocite.org/api/protocols.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

DEFAULT_API_BASE = "https://biocite.org"
DEFAULT_PROTOCOLS_DIR = pathlib.Path(__file__).resolve().parent.parent / "protocols"
USER_AGENT = "biocite-krt-cli/1.0 (+https://github.com/poplarity/biocite)"

KRT_SECTIONS: Tuple[str, ...] = (
    "Antibodies",
    "Chemicals, peptides, and recombinant proteins",
    "Critical commercial assays",
    "Experimental models: Cell lines",
    "Experimental models: Organisms/strains",
    "Consumables and buffers",
)

_HEADER_ALIASES: Dict[str, Tuple[str, ...]] = {
    "index": ("序号", "index", "no", "no.", "#"),
    "name": (
        "试剂/耗材名称",
        "试剂名称",
        "产品名称",
        "靶点/名称",
        "名称",
        "reagent or resource",
        "reagent",
        "resource",
        "product_name",
        "product name",
        "item",
        "name",
    ),
    "brand": (
        "选定品牌",
        "品牌",
        "brand",
        "source",
        "vendor",
        "supplier",
        "manufacturer",
        "company",
        "厂家",
        "厂商",
        "原进口品牌",
    ),
    "catalog": (
        "选定货号",
        "货号",
        "目录号",
        "catalog",
        "display_catalog",
        "catalog_number",
        "catalog number",
        "cat_no",
        "cat#",
        "cat",
        "sku",
        "identifier",
        "原货号",
    ),
    "rrid": ("rrid",),
    "cas": ("cas", "cas_no", "cas号", "cas 号", "cas number"),
    "category": (
        "实验角色",
        "品类",
        "类型",
        "分类",
        "角色",
        "category",
        "role",
        "type",
        "resource_type",
        "section",
    ),
    "status": ("采购状态", "核对状态", "状态", "status", "verification"),
}

_SUMMARY_INDEX_VALUES = {"合计", "总计", "total", "summary"}
_BLOCKED_STATUS_VALUES = {"受控危化", "blocked", "controlled"}
_CONFLICT_STATUS_VALUES = {"货号不符", "货号冲突", "conflict"}
_PENDING_MARKERS = {
    "待选货号",
    "待核实",
    "[待核实]",
    "tbd",
    "pending",
    "unknown",
    "n/a",
    "na",
    "-",
    "无",
}

_RRID_INLINE_RE = re.compile(r"\bRRID\s*:\s*([A-Za-z0-9_.-]+)", re.I)
_CAS_INLINE_RE = re.compile(r"\bCAS\s*:\s*(\d{2,7}-\d{2}-\d)\b", re.I)


def _clean_cell(value: Any) -> str:
    if value is None:
        return ""
    text = str(value).strip()
    # Strip Excel formula-injection guard prefix emitted by CSV exporters
    if len(text) >= 2 and text[0] == "'" and text[1] in ("=", "+", "-", "@"):
        text = text[1:].strip()
    return text.replace("\r", " ").replace("\n", " ").replace("\t", " ").strip()


def _normalize_header(raw: str) -> str:
    return re.sub(r"\s+", " ", raw.lstrip("\ufeff").strip().lower())


def _resolve_columns(headers: Sequence[str]) -> Dict[str, int]:
    norm_headers = [_normalize_header(h) for h in headers]
    resolved: Dict[str, int] = {}
    for field, aliases in _HEADER_ALIASES.items():
        for alias in aliases:
            alias_low = alias.lower()
            if alias_low in norm_headers:
                resolved[field] = norm_headers.index(alias_low)
                break
    return resolved


def _classify_krt_section(category_hint: str, name_hint: str, rrid: str = "", cas: str = "") -> str:
    cat = (category_hint or "").strip().lower()
    name = (name_hint or "").strip().lower()
    rrid_u = (rrid or "").strip().upper()

    if rrid_u.startswith("AB_"):
        return "Antibodies"
    if rrid_u.startswith("CVCL_"):
        return "Experimental models: Cell lines"

    if any(
        k in cat
        for k in (
            "antibody",
            "antibodies",
            "primary_antibody",
            "secondary_antibody",
            "isotype_control",
            "抗体",
            "一抗",
            "二抗",
            "同型对照",
        )
    ):
        return "Antibodies"

    if any(
        k in cat
        for k in (
            "organism",
            "strain",
            "animal",
            "models",
            "模式生物",
            "动物模型",
            "小鼠品系",
        )
    ):
        return "Experimental models: Organisms/strains"

    if any(
        k in cat
        for k in (
            "cell_line",
            "cell line",
            "细胞系",
            "细胞株",
        )
    ):
        return "Experimental models: Cell lines"

    if any(
        k in cat
        for k in (
            "kit",
            "kits",
            "assay",
            "试剂盒",
            "检测试剂盒",
        )
    ):
        return "Critical commercial assays"

    if any(
        k in cat
        for k in (
            "biochemical",
            "chemical",
            "compound",
            "small molecule",
            "drug",
            "probe",
            "protein",
            "peptide",
            "cytokine",
            "小分子",
            "化合物",
            "抑制剂",
            "探针",
            "重组蛋白",
            "蛋白",
            "多肽",
        )
    ):
        return "Chemicals, peptides, and recombinant proteins"

    if any(
        k in cat
        for k in (
            "buffer",
            "consumable",
            "reagent",
            "cell_tool",
            "耗材",
            "缓冲液",
            "裂解液",
            "培养工具",
            "培养基",
        )
    ):
        # Distinguish cultured cell lines vs media/matrigel in cell_tool
        if "cell_tool" in cat and any(
            m in name for m in ("hela", "a549", "hek293", "293t", "mcf-7", "hepg2", "jurkat", "thp-1")
        ):
            return "Experimental models: Cell lines"
        return "Consumables and buffers"

    # Fallback heuristic from name and CAS
    if any(k in name for k in ("anti-", "igg", "抗体", "一抗", "二抗", "单抗", "多抗", "同型对照")):
        return "Antibodies"
    if any(k in name for k in ("assay kit", "试剂盒", "cck-8", "elisa", "bca", "master mix")):
        return "Critical commercial assays"
    if cas or any(k in name for k in ("recombinant", "重组", "inhibitor", "抑制剂", "erastin", "rsl3", "y-27632")):
        return "Chemicals, peptides, and recombinant proteins"

    return "Consumables and buffers"


def _format_identifier(
    catalog: str,
    rrid: str = "",
    cas: str = "",
    status: str = "",
) -> str:
    st_low = (status or "").strip().lower()
    cat_raw = _clean_cell(catalog)
    rrid_raw = _clean_cell(rrid)
    cas_raw = _clean_cell(cas)

    if any(c in st_low for c in _CONFLICT_STATUS_VALUES) or "货号冲突" in cat_raw:
        return "[货号冲突待核实]"

    if any(p in st_low for p in ("待选货号", "待核实")):
        return "[待核实]"

    # Extract embedded RRID / CAS if user supplied a combined Identifier column
    if cat_raw:
        m_rrid = _RRID_INLINE_RE.search(cat_raw)
        if m_rrid and not rrid_raw:
            rrid_raw = m_rrid.group(1)
        m_cas = _CAS_INLINE_RE.search(cat_raw)
        if m_cas and not cas_raw:
            cas_raw = m_cas.group(1)
        # If catalog already looks like a formatted multi-part identifier, keep cat part clean
        if ";" in cat_raw and ("cat#" in cat_raw.lower() or "rrid:" in cat_raw.lower()):
            first_part = cat_raw.split(";")[0].strip()
            if first_part.lower().startswith("cat#"):
                cat_raw = first_part[4:].strip()
            elif first_part.lower().startswith(("rrid:", "cas:")):
                cat_raw = ""

    if rrid_raw.upper().startswith("RRID:"):
        rrid_raw = rrid_raw[5:].strip()
    if cas_raw.upper().startswith("CAS:"):
        cas_raw = cas_raw[4:].strip()

    if cat_raw.lower() in _PENDING_MARKERS:
        cat_raw = ""

    parts: List[str] = []
    if cat_raw:
        if cat_raw.lower().startswith("cat#"):
            cat_body = cat_raw[4:].lstrip("#").strip()
        else:
            cat_body = cat_raw.lstrip("#").strip()
        if cat_body:
            parts.append("Cat#" + cat_body)
    if rrid_raw and rrid_raw.lower() not in _PENDING_MARKERS:
        parts.append("RRID:" + rrid_raw)
    if cas_raw and cas_raw.lower() not in _PENDING_MARKERS:
        parts.append("CAS:" + cas_raw)

    return "; ".join(parts) if parts else "[待核实]"


def _detect_delimiter(sample_text: str, filename: str = "") -> str:
    lower_name = (filename or "").lower()
    if lower_name.endswith(".tsv"):
        return "\t"
    first_line = ""
    for line in sample_text.splitlines():
        if line.strip():
            first_line = line
            break
    if "\t" in first_line and first_line.count("\t") >= first_line.count(","):
        return "\t"
    if ";" in first_line and "," not in first_line:
        return ";"
    return ","


def parse_reagent_table(
    raw_text: str,
    *,
    filename: str = "",
    delimiter: Optional[str] = None,
    include_blocked: bool = False,
) -> List[Dict[str, str]]:
    """Parse CSV/TSV reagent table into normalized KRT entry dicts."""
    delim = delimiter or _detect_delimiter(raw_text, filename)
    reader = csv.reader(io.StringIO(raw_text.lstrip("\ufeff")), delimiter=delim)
    rows = [r for r in reader if any(_clean_cell(c) for c in r)]
    if not rows:
        return []

    headers = rows[0]
    col_map = _resolve_columns(headers)
    if "name" not in col_map and "brand" not in col_map and "catalog" not in col_map:
        raise ValueError(
            "无法识别表头列，请确保至少包含 名称/品牌/货号 或 name/source/catalog 等字段。"
        )

    entries: List[Dict[str, str]] = []
    for raw_row in rows[1:]:
        def get_col(key: str) -> str:
            idx = col_map.get(key)
            if idx is None or idx >= len(raw_row):
                return ""
            return _clean_cell(raw_row[idx])

        idx_val = get_col("index").lower()
        if idx_val in _SUMMARY_INDEX_VALUES:
            continue

        name = get_col("name")
        brand = get_col("brand")
        catalog = get_col("catalog")
        rrid = get_col("rrid")
        cas = get_col("cas")
        category = get_col("category")
        status = get_col("status")

        # Also check all status-like columns (e.g. BioCite 15-column CSV has both 核对状态 & 采购状态)
        extra_statuses = []
        for col_idx, h in enumerate(headers):
            nh = _normalize_header(h)
            if nh in ("核对状态", "采购状态", "状态", "status") and col_idx < len(raw_row):
                extra_statuses.append(_clean_cell(raw_row[col_idx]))
        combined_status = " ".join(s for s in ([status] + extra_statuses) if s)
        combined_status_low = combined_status.lower()

        # Skip trailing summary rows without index label
        if not brand and not catalog and (name.startswith("待采购 ") or name.lower().startswith("total")):
            continue

        if not include_blocked and any(b in combined_status_low for b in _BLOCKED_STATUS_VALUES):
            continue

        if not name and not catalog:
            continue

        identifier = _format_identifier(catalog, rrid=rrid, cas=cas, status=combined_status)
        source = brand if brand and brand.lower() not in _PENDING_MARKERS else "[待核实]"
        section = _classify_krt_section(category, name, rrid=rrid, cas=cas)

        entries.append(
            {
                "section": section,
                "resource": name or catalog,
                "source": source,
                "identifier": identifier,
            }
        )

    return entries


def parse_protocol_json(raw_text: str, *, tier: str = "original") -> List[Dict[str, str]]:
    """Parse a bundled BioCite protocol JSON file into normalized KRT entry dicts."""
    payload = json.loads(raw_text)
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError("JSON 文件缺少 items 列表。")

    entries: List[Dict[str, str]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        use_dom = False
        dom = item.get("domestic_alternative")
        if isinstance(dom, dict):
            if tier == "domestic":
                use_dom = True
            elif tier == "balanced" and item.get("balanced_tier_choice") == "domestic":
                use_dom = True

        active = dom if (use_dom and isinstance(dom, dict)) else item
        name = _clean_cell(item.get("name"))
        brand = _clean_cell(active.get("brand"))
        catalog = _clean_cell(active.get("catalog"))
        rrid = _clean_cell(active.get("rrid"))
        cas = _clean_cell(active.get("cas"))
        role = _clean_cell(item.get("role") or item.get("role_label"))

        identifier = _format_identifier(catalog, rrid=rrid, cas=cas)
        section = _classify_krt_section(role, name, rrid=rrid, cas=cas)
        entries.append(
            {
                "section": section,
                "resource": name or catalog,
                "source": brand or "[待核实]",
                "identifier": identifier,
            }
        )
    return entries


def format_krt(
    entries: Sequence[Dict[str, str]],
    *,
    fmt: str = "tsv",
    include_sections: bool = True,
) -> str:
    """Render normalized KRT entries as STAR Methods TSV or GitHub-Flavored Markdown."""
    grouped: Dict[str, List[Dict[str, str]]] = {sec: [] for sec in KRT_SECTIONS}
    for entry in entries:
        sec = entry.get("section") or "Consumables and buffers"
        if sec not in grouped:
            grouped[sec] = []
        grouped[sec].append(entry)

    if fmt == "tsv":
        lines = ["REAGENT or RESOURCE\tSOURCE\tIDENTIFIER"]
        if include_sections:
            for sec in KRT_SECTIONS:
                sec_items = grouped.get(sec) or []
                if not sec_items:
                    continue
                lines.append(f"{sec}\t\t")
                for e in sec_items:
                    lines.append(f"{e['resource']}\t{e['source']}\t{e['identifier']}")
        else:
            for e in entries:
                lines.append(f"{e['resource']}\t{e['source']}\t{e['identifier']}")
        return "\n".join(lines) + "\n"

    if fmt == "md":
        def esc(s: str) -> str:
            return s.replace("|", "\\|")

        lines = [
            "| REAGENT or RESOURCE | SOURCE | IDENTIFIER |",
            "|---|---|---|",
        ]
        if include_sections:
            for sec in KRT_SECTIONS:
                sec_items = grouped.get(sec) or []
                if not sec_items:
                    continue
                lines.append(f"| **{esc(sec)}** | | |")
                for e in sec_items:
                    lines.append(
                        f"| {esc(e['resource'])} | {esc(e['source'])} | {esc(e['identifier'])} |"
                    )
        else:
            for e in entries:
                lines.append(
                    f"| {esc(e['resource'])} | {esc(e['source'])} | {esc(e['identifier'])} |"
                )
        return "\n".join(lines) + "\n"

    raise ValueError(f"不支持的输出格式: {fmt}")


def load_local_protocols(protocols_dir: pathlib.Path) -> List[Dict[str, Any]]:
    """Load all local protocols/*.json files sorted by slug."""
    if not protocols_dir.is_dir():
        return []
    records: List[Dict[str, Any]] = []
    for path in sorted(protocols_dir.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and data.get("slug"):
            records.append(data)
    return records


def fetch_online_protocols(
    *,
    slug: str = "",
    api_base: str = DEFAULT_API_BASE,
    timeout: int = 10,
) -> Any:
    """Query the public read-only BioCite protocols endpoint."""
    base = api_base.rstrip("/")
    if slug:
        url = f"{base}/api/protocols/{urllib.parse.quote(slug)}"
    else:
        url = f"{base}/api/protocols"
    req = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def render_protocol_list_text(protocols: Sequence[Dict[str, Any]]) -> str:
    if not protocols:
        return "未找到可用实验试剂清单。\n"
    lines = [
        f"共 {len(protocols)} 套实验试剂清单：",
        "",
        f"{'Slug':<22} {'分类':<14} {'项数':>4}  名称",
        "-" * 78,
    ]
    for p in protocols:
        slug = str(p.get("slug") or "")
        cat = str(p.get("category") or p.get("category_label_zh") or "")
        items = p.get("items")
        count = len(items) if isinstance(items, list) else int(p.get("item_count") or 0)
        title = str(p.get("title") or p.get("title_zh") or "")
        lines.append(f"{slug:<22} {cat:<14} {count:>4}  {title}")
    lines.append("")
    lines.append("查看单个清单明细: python3 tools/biocite_krt.py list-protocols --slug <slug>")
    return "\n".join(lines) + "\n"


def render_protocol_detail_text(proto: Dict[str, Any]) -> str:
    title = str(proto.get("title") or proto.get("title_zh") or proto.get("slug") or "")
    url = str(proto.get("url") or "")
    summary = str(proto.get("summary") or proto.get("summary_zh") or "")
    lines = [title]
    if url:
        lines.append(f"在线链接: {url}")
    if summary:
        lines.append(summary)
    lines.append("")

    # Support both local JSON schema (`items`) and online API schema (`explicit_items`)
    items = proto.get("items")
    if isinstance(items, list):
        lines.append(f"试剂与耗材 ({len(items)} 项):")
        for idx, it in enumerate(items, 1):
            ident = _format_identifier(
                str(it.get("catalog") or ""),
                rrid=str(it.get("rrid") or ""),
                cas=str(it.get("cas") or ""),
            )
            cond = f" | {it['condition']}" if it.get("condition") else ""
            lines.append(f"  {idx:>2}. {it.get('name', '')} | {it.get('brand', '')} ({ident}){cond}")
    elif isinstance(proto.get("explicit_items"), list):
        exp_items = proto["explicit_items"]
        lines.append(f"试剂与耗材 ({len(exp_items)} 项):")
        for idx, it in enumerate(exp_items, 1):
            mr = it.get("matched_reagent") or {}
            ident = _format_identifier(
                str(mr.get("display_catalog") or mr.get("catalog") or ""),
                rrid=str(mr.get("rrid") or ""),
                cas=str(mr.get("cas") or ""),
            )
            cond = f" | {it['condition_display']}" if it.get("condition_display") else ""
            lines.append(f"  {idx:>2}. {it.get('name', '')} | {mr.get('brand', '')} ({ident}){cond}")

    pitfalls = proto.get("pitfalls") or proto.get("key_pitfalls") or []
    if pitfalls:
        lines.append("")
        lines.append("注意事项:")
        for note in pitfalls:
            lines.append(f"  - {note}")

    ruo = proto.get("ruo_notice") or proto.get("ruo_disclaimer")
    if ruo:
        lines.append("")
        lines.append(str(ruo))
    return "\n".join(lines) + "\n"


def _cmd_convert(args: argparse.Namespace) -> int:
    input_path = args.input
    if input_path == "-":
        raw_text = sys.stdin.read()
        filename = ""
    else:
        p = pathlib.Path(input_path)
        if not p.is_file():
            sys.stderr.write(f"错误: 找不到输入文件 {input_path}\n")
            return 2
        raw_text = p.read_text(encoding="utf-8-sig")
        filename = p.name

    try:
        if filename.lower().endswith(".json") or raw_text.lstrip().startswith("{"):
            entries = parse_protocol_json(raw_text, tier=args.tier)
        else:
            entries = parse_reagent_table(
                raw_text,
                filename=filename,
                delimiter=args.delimiter,
                include_blocked=args.include_blocked,
            )
    except (ValueError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"解析失败: {exc}\n")
        return 2

    output_text = format_krt(
        entries,
        fmt=args.format,
        include_sections=not args.no_sections,
    )

    if args.output:
        out_path = pathlib.Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        encoding = "utf-8-sig" if args.bom else "utf-8"
        out_path.write_text(output_text, encoding=encoding)
    else:
        sys.stdout.write(output_text)
    return 0


def _cmd_list_protocols(args: argparse.Namespace) -> int:
    if args.online:
        try:
            payload = fetch_online_protocols(
                slug=args.slug or "",
                api_base=args.api_base,
                timeout=args.timeout,
            )
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            sys.stderr.write(f"在线查询失败: {exc}\n")
            return 1
        if args.json:
            sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
            return 0
        if args.slug:
            if not isinstance(payload, dict) or not payload.get("ok", True):
                sys.stderr.write(f"未找到在线清单: {args.slug}\n")
                return 1
            sys.stdout.write(render_protocol_detail_text(payload))
            return 0
        protocols = payload.get("protocols", []) if isinstance(payload, dict) else []
        sys.stdout.write(render_protocol_list_text(protocols))
        return 0

    protocols_dir = pathlib.Path(args.protocols_dir)
    local_list = load_local_protocols(protocols_dir)
    if args.slug:
        target = args.slug.strip().lower()
        matched = next((p for p in local_list if str(p.get("slug", "")).lower() == target), None)
        if matched is None:
            sys.stderr.write(f"未找到本地清单: {args.slug}\n")
            return 1
        if args.json:
            sys.stdout.write(json.dumps(matched, ensure_ascii=False, indent=2) + "\n")
        else:
            sys.stdout.write(render_protocol_detail_text(matched))
        return 0

    if args.json:
        sys.stdout.write(json.dumps(local_list, ensure_ascii=False, indent=2) + "\n")
    else:
        sys.stdout.write(render_protocol_list_text(local_list))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="biocite_krt.py",
        description="BioCite STAR Methods Key Resources Table (KRT) 转换与本地实验清单查看工具",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_conv = sub.add_parser(
        "convert",
        help="将 BioCite 导出 CSV、通用试剂 CSV/TSV 或本地协议 JSON 转换为 STAR Methods KRT",
    )
    p_conv.add_argument("input", help="输入文件路径 (.csv / .tsv / .json)，传 - 表示从标准输入读取")
    p_conv.add_argument(
        "--format",
        choices=("tsv", "md"),
        default="tsv",
        help="输出格式: tsv (默认，适用于 Word/Excel 粘贴) 或 md (Markdown 表格)",
    )
    p_conv.add_argument("-o", "--output", default="", help="输出文件路径（不指定则打印到标准输出）")
    p_conv.add_argument("--delimiter", default=None, help="手动指定分隔符，如 ',' 或 '\\t'")
    p_conv.add_argument(
        "--tier",
        choices=("original", "balanced", "domestic"),
        default="original",
        help="当输入为本地协议 JSON 时指定方案档位 (默认 original)",
    )
    p_conv.add_argument("--bom", action="store_true", help="写出文件时附加 UTF-8 BOM，便于 Excel 直接打开")
    p_conv.add_argument("--include-blocked", action="store_true", help="保留标记为受控危化的条目（默认跳过）")
    p_conv.add_argument("--no-sections", action="store_true", help="不插入 STAR Methods 分类分组行")
    p_conv.set_defaults(func=_cmd_convert)

    p_list = sub.add_parser(
        "list-protocols",
        help="列出或查看本地 protocols/*.json 实验试剂清单（可选 --online 查询在线接口）",
    )
    p_list.add_argument("--slug", default="", help="查看指定实验清单的试剂明细，如 phospho-wb")
    p_list.add_argument(
        "--protocols-dir",
        default=str(DEFAULT_PROTOCOLS_DIR),
        help="本地协议 JSON 目录（默认读取本仓库 protocols/）",
    )
    p_list.add_argument("--online", action="store_true", help="改为查询 https://biocite.org/api/protocols")
    p_list.add_argument("--api-base", default=DEFAULT_API_BASE, help="在线查询基础地址")
    p_list.add_argument("--timeout", type=int, default=10, help="在线查询超时秒数（默认 10）")
    p_list.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    p_list.set_defaults(func=_cmd_list_protocols)

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
