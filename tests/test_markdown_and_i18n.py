import importlib
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import httpx
import yaml
from dify_plugin.entities.tool import ToolLabelEnum

from flashdata.client import JOBS_URL, QUERY_URL, FlashDataClient, FlashDataError
from scripts.build_plugins import CATALOG, ROOT, build_source
from tools.get_job_results import GetJobResultsTool
from tools.google_search import GoogleSearchTool

JOB = "job_00000000-0000-4000-8000-000000000002"
CJK_RE = re.compile(r"[\u3400-\u4DBF\u4E00-\u9FFF]")
CODE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
BANNED_PATTERNS = [
    re.compile(r"\beligible\s+(?:teams?|new\s+accounts?)\b", re.IGNORECASE),
    re.compile(r"\b(?:re)?captcha\b|\bturnstile\b|\bhcaptcha\b|\banti-bot\b|\bbypass\b", re.IGNORECASE),
    re.compile(r"paid\s+flashdata\s+api|使用付费\s*flashdata\s*api", re.IGNORECASE),
]


class MarkdownResponseFormatTest(unittest.TestCase):
    def test_markdown_response_format_realtime_all_sources(self):
        for source in CATALOG:
            if source == "youtube_download":
                continue
            module = importlib.import_module("tools." + source)
            cls = getattr(module, "".join(w.title() for w in source.split("_")) + "Tool")
            md = f"# {source}\n\n- Result 1"
            api_resp = {
                "source": source,
                "status": "done",
                "usage": {"credits": 0.01},
                "created_at": "2026-11-28T00:00:00.000Z",
                "content": md,
            }
            with self.subTest(source=source), patch(
                "httpx.Client.request", return_value=httpx.Response(200, json=api_resp)
            ) as request:
                messages = list(
                    cls.from_credentials({"api_key": "fixture-key"}).invoke(
                        {
                            "query": "Dify",
                            "video_id": "dQw4w9WgXcQ",
                            "handle": "@GoogleDevelopers",
                            "response_format": "markdown",
                        }
                    )
                )
            self.assertEqual(request.call_args.args, ("POST", QUERY_URL))
            self.assertEqual(request.call_args.kwargs["headers"]["X-Respond-With"], "markdown")
            self.assertEqual(request.call_args.kwargs["headers"]["Accept"], "application/json")
            self.assertEqual(messages[0].message.text, md)
            self.assertEqual(messages[1].message.json_object, api_resp)

    def test_markdown_response_format_get_job_results(self):
        md = "# YouTube download\n\n- File ready"
        status_resp = {"job": {"id": JOB, "status": "completed"}}
        output_resp = {"source": "youtube_download", "status": "done", "content": md}
        responses = [
            httpx.Response(200, json=status_resp),
            httpx.Response(200, json=output_resp),
        ]
        with patch("httpx.Client.request", side_effect=responses) as request:
            messages = list(
                GetJobResultsTool.from_credentials({"api_key": "fixture-key"}).invoke(
                    {"job_id": JOB, "response_format": "markdown"}
                )
            )
        self.assertEqual(request.call_count, 2)
        self.assertEqual(request.call_args_list[1].args, ("GET", f"{JOBS_URL}/{JOB}/results"))
        self.assertEqual(request.call_args_list[1].kwargs["headers"]["X-Respond-With"], "markdown")
        self.assertEqual(messages[0].message.text, md)
        self.assertEqual(messages[1].message.json_object["output"], output_resp)

    def test_invalid_response_format_rejected_before_network(self):
        with patch("httpx.Client.request") as request:
            for bad in ("xml", "html", "text", 123):
                with self.subTest(bad=bad), self.assertRaises(FlashDataError):
                    list(
                        GoogleSearchTool.from_credentials({"api_key": "fixture-key"}).invoke(
                            {"query": "Dify", "response_format": bad}
                        )
                    )
        request.assert_not_called()

    def test_markdown_missing_content_raises(self):
        with patch("httpx.Client.request", return_value=httpx.Response(200, json={"status": "done", "results": []})):
            with self.assertRaises(FlashDataError):
                FlashDataClient("fixture-key").query({"source": "google_search"}, response_format="markdown")


class MultilingualAndGuardrailTest(unittest.TestCase):
    def test_root_and_staged_packages_have_trilingual_metadata_and_readmes(self):
        valid_tags = {e.value for e in ToolLabelEnum}

        # Check root bundled plugin
        root_manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text())
        self.assertEqual(root_manifest["version"], "0.2.7")
        for locale in ("en_US", "zh_Hans", "ja_JP"):
            self.assertTrue(root_manifest["label"].get(locale))
            self.assertTrue(root_manifest["description"].get(locale))
        self.assertTrue(set(root_manifest["tags"]) <= valid_tags)
        self.assertTrue((ROOT / "readme/README_zh_Hans.md").is_file())
        self.assertTrue((ROOT / "readme/README_ja_JP.md").is_file())

        root_en = (ROOT / "README.md").read_text()
        self.assertEqual(len(CJK_RE.findall(CODE_BLOCK_RE.sub("", root_en))), 0)
        self.assertIn("free trial (no credit card required)", root_en.lower())
        self.assertIn("$0.40", root_en)
        self.assertIn("$0.20", root_en)
        self.assertIn("$0.04", root_en)
        for pat in BANNED_PATTERNS:
            self.assertIsNone(pat.search(root_en))
            self.assertIsNone(pat.search(json.dumps(root_manifest, ensure_ascii=False)))

        # Check all 15 staged independent plugins
        for source in CATALOG:
            with self.subTest(source=source), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp) / source
                manifest = build_source(source, directory)
                self.assertEqual(manifest["version"], "0.1.7")
                self.assertTrue(set(manifest["tags"]) <= valid_tags)
                for locale in ("en_US", "zh_Hans", "ja_JP"):
                    self.assertTrue(manifest["label"].get(locale))
                    self.assertTrue(manifest["description"].get(locale))
                self.assertTrue((directory / "readme/README_zh_Hans.md").is_file())
                self.assertTrue((directory / "readme/README_ja_JP.md").is_file())

                en_text = (directory / "README.md").read_text()
                zh_text = (directory / "readme/README_zh_Hans.md").read_text()
                ja_text = (directory / "readme/README_ja_JP.md").read_text()
                self.assertEqual(len(CJK_RE.findall(CODE_BLOCK_RE.sub("", en_text))), 0)
                self.assertIn("free trial (no credit card required)", en_text.lower())
                self.assertIn("免费试用", zh_text)
                self.assertIn("無料トライアル", ja_text)
                for blob in (en_text, zh_text, ja_text, json.dumps(manifest, ensure_ascii=False)):
                    for pat in BANNED_PATTERNS:
                        self.assertIsNone(pat.search(blob), f"Banned match in {source}: {pat.pattern}")


if __name__ == "__main__":
    unittest.main()
