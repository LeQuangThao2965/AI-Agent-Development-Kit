import asyncio
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock

import yaml

import hermes_ai_tools as installer


class HermesAIToolsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packs = installer.packages()

    def test_packages_cover_four_toggleable_plugins(self):
        self.assertEqual(tuple(self.packs), ("vieneu-tts", "rtk-token-killer", "meme-sounds", "cinematic-sfx"))
        counts = {name: sum(k.endswith("/SKILL.md") for k in files) for name, files in self.packs.items()}
        self.assertEqual(counts, {"vieneu-tts": 1, "rtk-token-killer": 1, "meme-sounds": 1, "cinematic-sfx": 1})
        for name, files in self.packs.items():
            self.assertIn("mcp.json", files)
            conf = json.loads(files["mcp.json"])
            self.assertIn(installer.SERVERS[name], conf["mcpServers"])

    def test_skill_frontmatter_valid(self):
        for name, files in self.packs.items():
            for rel, raw in files.items():
                if not rel.endswith("/SKILL.md"):
                    continue
                text = raw.decode("utf-8")
                self.assertTrue(text.startswith("---\n"))
                hdr = text.split("\n---\n", 1)[0][4:]
                data = yaml.safe_load(hdr)
                self.assertEqual(data["name"], Path(rel).parent.name)
                self.assertTrue(data.get("description"))

    def test_repeated_install_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            (home / "config.yaml").write_text("model: keep-me\n", encoding="utf-8")
            states = installer.check_profile(home, self.packs)
            enabled = set()

            def fake_hermes(*args):
                if args == ("plugins", "list", "--user", "--enabled", "--json"):
                    return json.dumps([{"name": x, "status": "enabled"} for x in enabled])
                if args[:2] == ("plugins", "enable"):
                    enabled.add(args[2])
                return ""

            with mock.patch.object(installer, "hermes", side_effect=fake_hermes):
                installer.install(home, self.packs, states)
                second = installer.check_profile(home, self.packs)
                installer.install(home, self.packs, second)
            self.assertTrue(all(v == "same" for v in second.values()))
            self.assertEqual(enabled, set(installer.NAMES))

    def test_real_mcp_probe_all_three_servers(self):
        async def one(plugin):
            server_key = installer.SERVERS[plugin]
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                files = self.packs[plugin]
                for rel, raw in files.items():
                    dest = root / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(raw)
                conf = json.loads(files["mcp.json"])
                cfg = conf["mcpServers"][server_key]
                cfg["args"] = [x.replace("${PLUGIN_ROOT}", str(root)) for x in cfg["args"]]
                cfg["cwd"] = str(root)
                return await installer.probe(server_key, cfg)

        self.assertIn("6 tools", asyncio.run(one("vieneu-tts")))
        self.assertIn("4 tools", asyncio.run(one("rtk-token-killer")))
        self.assertIn("5 tools", asyncio.run(one("meme-sounds")))
        self.assertIn("5 tools", asyncio.run(one("cinematic-sfx")))


if __name__ == "__main__":
    unittest.main()
