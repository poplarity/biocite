#!/usr/bin/env python3
"""Unit tests for tools/biocite_krt.py and bundled protocols/*.json files."""

from __future__ import annotations

import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import biocite_krt  # noqa: E402


class TestBioCiteKrtConverter(unittest.TestCase):
    def test_convert_biocite_15col_procurement_csv(self) -> None:
        sample_csv = (
            "\ufeff序号,来源分组,实验角色,试剂/耗材名称,核对状态,采购状态,选定方案,选定品牌,选定货号,"
            "包装规格与条件,数量,文献引用数,原品牌参考价(RMB),选定参考价(RMB),差价与注意事项\n"
            "1,原文提及,一抗,p-AKT (Ser473) 兔多抗,精确匹配,待采购,原品牌,Cell Signaling Technology,#9271,"
            "100 μL,1,3049,¥2600-3600,¥2600-3600,\n"
            "2,原文提及,一抗,GAPDH 内参,精确匹配,实验室已有,国产替代,Proteintech,60004-1-Ig,"
            "150 μL,0,3741,¥2800-4200,¥0 (已有),\n"
            "3,原文提及,一抗,p-STAT3 未注货号,待选货号,待选货号,待核实,CST,[待核实],"
            "WB 1:1000,1,0,,待询价,\n"
            "4,原文提及,小分子,Cisplatin 顺铂,货号不符,货号不符,原品牌,Selleck,S9999,"
            "10 mg,1,0,,待询价,\n"
            "5,原文提及,小分子,Chloroform 氯仿,受控危化,受控危化,原品牌,Sigma,C2432,"
            "500 mL,0,0,,受控,\n"
            "6,配套补充,试剂盒,BCA 蛋白定量试剂盒,精确匹配,待采购,国产替代,Beyotime,'=P0012,"
            "500T,1,1430,¥850-2400,¥120-580,\n"
            "合计,磷酸化 WB,,待采购 3 项,另有 1 项待确认,均衡方案,,,,,,,¥6250-10200,¥2720-4180,\n"
        )

        entries = biocite_krt.parse_reagent_table(sample_csv, filename="BioCite_PI采购审批单.csv")
        self.assertEqual(len(entries), 5)

        by_name = {e["resource"]: e for e in entries}
        self.assertEqual(by_name["p-AKT (Ser473) 兔多抗"]["section"], "Antibodies")
        self.assertEqual(by_name["p-AKT (Ser473) 兔多抗"]["identifier"], "Cat#9271")
        # Lab-owned items are still used in the experiment and stay in KRT
        self.assertIn("GAPDH 内参", by_name)
        self.assertEqual(by_name["GAPDH 内参"]["identifier"], "Cat#60004-1-Ig")
        # Unconfirmed items remain [待核实]
        self.assertEqual(by_name["p-STAT3 未注货号"]["identifier"], "[待核实]")
        # Mismatched catalog rows are flagged cleanly
        self.assertEqual(by_name["Cisplatin 顺铂"]["identifier"], "[货号冲突待核实]")
        # Controlled/blocked reagent skipped by default
        self.assertNotIn("Chloroform 氯仿", by_name)
        # Excel formula-injection guard prefix stripped
        self.assertEqual(by_name["BCA 蛋白定量试剂盒"]["section"], "Critical commercial assays")
        self.assertEqual(by_name["BCA 蛋白定量试剂盒"]["identifier"], "Cat#=P0012")

    def test_convert_generic_tsv_and_markdown_output(self) -> None:
        sample_tsv = (
            "产品名称\t品牌\t货号\tRRID\tCAS\t类型\n"
            "Anti-GPX4 Rabbit mAb\tAbcam\tab125066\tRRID:AB_10973901\t\t抗体\n"
            "Erastin\tSelleck\tCat#S7242\t\t571203-78-6\t小分子\n"
            "HeLa | WT\tATCC\tCCL-2\tCVCL_0030\t\t细胞系\n"
            "Unknown Buffer\t\t\t\t\t缓冲液\n"
        )
        entries = biocite_krt.parse_reagent_table(sample_tsv, filename="reagents.tsv")
        tsv_out = biocite_krt.format_krt(entries, fmt="tsv")
        self.assertTrue(tsv_out.startswith("REAGENT or RESOURCE\tSOURCE\tIDENTIFIER\n"))
        self.assertIn("Antibodies\t\t\n", tsv_out)
        self.assertIn("Anti-GPX4 Rabbit mAb\tAbcam\tCat#ab125066; RRID:AB_10973901\n", tsv_out)
        self.assertIn("Erastin\tSelleck\tCat#S7242; CAS:571203-78-6\n", tsv_out)
        self.assertIn("Experimental models: Cell lines\t\t\n", tsv_out)
        self.assertIn("Unknown Buffer\t[待核实]\t[待核实]\n", tsv_out)

        md_out = biocite_krt.format_krt(entries, fmt="md")
        self.assertIn("| REAGENT or RESOURCE | SOURCE | IDENTIFIER |", md_out)
        self.assertIn("| **Antibodies** | | |", md_out)
        self.assertIn("| HeLa \\| WT | ATCC | Cat#CCL-2; RRID:CVCL_0030 |", md_out)

    def test_cli_convert_file_and_protocol_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = pathlib.Path(tmpdir)
            in_csv = tmp / "input.csv"
            out_tsv = tmp / "out.tsv"
            in_csv.write_text(
                "品牌,货号,产品名称,RRID,类型\n"
                "Abcam,ab8245,GAPDH antibody,AB_2107448,antibody\n"
                "Beyotime,,Self-made Lysis Buffer,,buffer\n",
                encoding="utf-8",
            )

            rc = biocite_krt.main(["convert", str(in_csv), "--format", "tsv", "-o", str(out_tsv)])
            self.assertEqual(rc, 0)
            written = out_tsv.read_text(encoding="utf-8")
            self.assertIn("GAPDH antibody\tAbcam\tCat#ab8245; RRID:AB_2107448", written)
            self.assertIn("Self-made Lysis Buffer\tBeyotime\t[待核实]", written)

            # Also verify converting bundled JSON protocol in domestic tier
            proto_json = REPO_ROOT / "protocols" / "phospho-wb.json"
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc2 = biocite_krt.main(["convert", str(proto_json), "--tier", "domestic", "--format", "md"])
            self.assertEqual(rc2, 0)
            md_text = buf.getvalue()
            self.assertIn("Proteintech", md_text)
            self.assertIn("Cat#66444-1-Ig; RRID:AB_2782958", md_text)

    def test_list_protocols_offline_and_mocked_online(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = biocite_krt.main(["list-protocols"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("共 10 套实验试剂清单", out)
        self.assertIn("phospho-wb", out)
        self.assertIn("organoid-3d-culture", out)

        detail_buf = io.StringIO()
        with redirect_stdout(detail_buf):
            rc_detail = biocite_krt.main(["list-protocols", "--slug", "phospho-wb"])
        self.assertEqual(rc_detail, 0)
        self.assertIn("https://biocite.org/protocols/phospho-wb", detail_buf.getvalue())
        self.assertIn("Cat#9271; RRID:AB_329825", detail_buf.getvalue())

        # Missing slug returns non-zero exit code
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            rc_miss = biocite_krt.main(["list-protocols", "--slug", "nonexistent-slug"])
        self.assertNotEqual(rc_miss, 0)

        # Mocked --online query (no live network call)
        fake_resp_data = json.dumps(
            {
                "ok": True,
                "protocols": [
                    {
                        "slug": "phospho-wb",
                        "category_label_zh": "蛋白印迹 WB",
                        "item_count": 14,
                        "title_zh": "磷酸化蛋白 Western Blot 试剂清单（p-AKT Ser473）",
                    }
                ],
            }
        ).encode("utf-8")

        class _FakeResp(io.BytesIO):
            def __enter__(self) -> "_FakeResp":
                return self

            def __exit__(self, *exc: object) -> None:
                return None

        with mock.patch("urllib.request.urlopen", return_value=_FakeResp(fake_resp_data)):
            online_buf = io.StringIO()
            with redirect_stdout(online_buf):
                rc_online = biocite_krt.main(["list-protocols", "--online"])
            self.assertEqual(rc_online, 0)
            self.assertIn("phospho-wb", online_buf.getvalue())

    def test_bundled_protocols_json_integrity(self) -> None:
        protos = biocite_krt.load_local_protocols(REPO_ROOT / "protocols")
        self.assertEqual(len(protos), 10)
        required_keys = {"slug", "title", "assay_type", "url", "items", "pitfalls", "steps", "ruo_notice"}
        for p in protos:
            self.assertTrue(required_keys.issubset(p.keys()), f"Missing keys in {p.get('slug')}")
            self.assertTrue(p["url"].startswith("https://biocite.org/protocols/"))
            self.assertGreater(len(p["items"]), 0)
            for item in p["items"]:
                self.assertTrue(item["biocite_url"].startswith("https://biocite.org/reagent/"))
                self.assertTrue(item["brand"])
                self.assertTrue(item["catalog"])

    def test_workbench_csv_stdin_no_sections_and_errors(self) -> None:
        wb_csv = (
            "品类,品牌,货号,靶点/名称\n"
            "antibodies,Cell Signaling Technology,#8173,H3K27ac Rabbit mAb\n"
            "biochemicals,Selleck,S7242,Erastin\n"
        )
        with mock.patch("sys.stdin", io.StringIO(wb_csv)):
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = biocite_krt.main(["convert", "-", "--format", "tsv", "--no-sections"])
            self.assertEqual(rc, 0)
            lines = buf.getvalue().strip().splitlines()
            self.assertEqual(lines[0], "REAGENT or RESOURCE\tSOURCE\tIDENTIFIER")
            self.assertEqual(len(lines), 3)
            self.assertIn("H3K27ac Rabbit mAb\tCell Signaling Technology\tCat#8173", lines[1])

        # Invalid headers return exit code 2
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_csv = pathlib.Path(tmpdir) / "bad.csv"
            bad_csv.write_text("colA,colB\n1,2\n", encoding="utf-8")
            err = io.StringIO()
            with redirect_stderr(err):
                rc_bad = biocite_krt.main(["convert", str(bad_csv)])
            self.assertEqual(rc_bad, 2)

        # Online network error returns exit code 1 cleanly
        with mock.patch("urllib.request.urlopen", side_effect=OSError("offline")):
            with mock.patch("biocite_krt.fetch_online_protocols", side_effect=biocite_krt.urllib.error.URLError("offline")):
                err2 = io.StringIO()
                with redirect_stderr(err2):
                    rc_net = biocite_krt.main(["list-protocols", "--online"])
                self.assertEqual(rc_net, 1)


if __name__ == "__main__":
    unittest.main()
