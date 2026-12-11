import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from scripts.build_bundle import build_bundle
from scripts.build_plugin import build_plugin

ROOT = Path(__file__).resolve().parents[1]


class PluginTest(unittest.TestCase):
    def test_manifests(self):
        names = ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]
        manifests = [json.loads((ROOT / n).read_text()) for n in names]
        for field in ("name", "version", "license"):
            self.assertEqual(len({m[field] for m in manifests}), 1)
        self.assertEqual(manifests[2]["skills"], "./skills/")
        self.assertEqual(manifests[2]["mcpServers"], "./.mcp.json")
        endpoint = "https://paperswithbacktest.com/api/mcp"
        portable = json.loads((ROOT / "mcp.json").read_text())["mcpServers"]["papers-with-backtest"]
        compat = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]["papers-with-backtest"]
        self.assertEqual(portable["url"], endpoint)
        self.assertEqual(compat, {"type": "http", "url": endpoint})
        self.assertEqual(portable["type"], "streamable-http")
        self.assertEqual(portable["extensions"]["com.openai"]["auth"]["client"]["mode"], "dcr")

    def test_zip_is_reproducible_and_allowlisted(self):
        with TemporaryDirectory() as temp:
            a, b = Path(temp) / "a.zip", Path(temp) / "b.zip"
            build_plugin(a)
            build_plugin(b)
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with ZipFile(a) as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                self.assertIn("LICENSE", names)
                for entry in build_bundle()["skills"]:
                    self.assertEqual(archive.read(f"skills/{entry['name']}/SKILL.md").decode(),
                                     entry["content"])
                self.assertTrue(all(n.endswith("/SKILL.md") or n in {
                    "plugin.json", "mcp.json", ".mcp.json", ".claude-plugin/plugin.json",
                    ".codex-plugin/plugin.json", ".claude-plugin/marketplace.json",
                    ".agents/plugins/marketplace.json", "assets/icon.png", "README.md",
                    "LICENSE"} for n in names))

    def test_marketplaces_install_the_packaged_plugin(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "plugin.zip"
            build_plugin(path)
            with ZipFile(path) as archive:
                manifest = json.loads(archive.read("plugin.json"))
                for filename in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
                    marketplace = json.loads(archive.read(filename))
                    self.assertEqual(marketplace["name"], "papers-with-backtest")
                    self.assertEqual(len(marketplace["plugins"]), 1)
                    entry = marketplace["plugins"][0]
                    self.assertEqual(entry["name"], manifest["name"])
                    self.assertEqual(entry["source"], "./")
                interface = manifest["extensions"]["com.openai"]["interface"]
                claude = json.loads(archive.read(".claude-plugin/plugin.json"))
                self.assertEqual(claude["privacyPolicyUrl"], interface["privacyPolicyURL"])
                for icon in (claude["icon"], interface["logo"]):
                    self.assertTrue(archive.read(icon.removeprefix("./")).startswith(b"\x89PNG\r\n\x1a\n"))
