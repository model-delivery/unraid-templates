#!/usr/bin/env python3
"""Checks the Unraid template: well-formed, and holding what Community
Applications and the registry's image need. Standard library only; no network."""

import pathlib
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "model-delivery-registry.xml"
RAW = "https://raw.githubusercontent.com/model-delivery/unraid-templates/main/"


class TemplateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = ET.parse(TEMPLATE).getroot()
        cls.configs = cls.root.findall("Config")

    def text(self, tag):
        found = self.root.find(tag)
        self.assertIsNotNone(found, f"<{tag}> is missing")
        return (found.text or "").strip()

    def test_required_fields_are_filled(self):
        for tag in ("Name", "Repository", "Registry", "Network", "Support", "Project",
                    "Overview", "Category", "WebUI", "TemplateURL", "Icon"):
            with self.subTest(tag=tag):
                self.assertTrue(self.text(tag), f"<{tag}> is empty")

    def test_image_is_the_published_one(self):
        self.assertEqual(self.text("Repository"), "ghcr.io/model-delivery/registry:latest")
        self.assertEqual(self.text("Privileged"), "false")

    def test_links_point_at_files_in_this_repository(self):
        self.assertEqual(self.text("TemplateURL"), RAW + TEMPLATE.name)
        icon = self.text("Icon")
        self.assertTrue(icon.startswith(RAW), icon)
        self.assertTrue((ROOT / icon[len(RAW):]).is_file(), f"{icon} names a file that is not here")

    def test_runs_as_the_user_unraid_gives_its_folders_to(self):
        # The image's own user cannot write to a folder Unraid created; see README.
        self.assertIn("--user 99:100", self.text("ExtraParams"))

    def test_port_and_data_path(self):
        ports = [c for c in self.configs if c.get("Type") == "Port"]
        paths = [c for c in self.configs if c.get("Type") == "Path"]
        self.assertEqual([(c.get("Target"), c.get("Mode")) for c in ports], [("8080", "tcp")])
        self.assertEqual([(c.get("Target"), c.get("Mode")) for c in paths], [("/data", "rw")])
        self.assertIn("[PORT:8080]", self.text("WebUI"))

    def test_every_setting_is_described_and_well_formed(self):
        seen = set()
        for config in self.configs:
            name = config.get("Name")
            with self.subTest(setting=name):
                self.assertIn(config.get("Type"), ("Port", "Path", "Variable"))
                self.assertIn(config.get("Display"), ("always", "advanced"))
                self.assertTrue(config.get("Description"), "no description")
                self.assertNotIn(config.get("Target"), seen, "set twice")
                seen.add(config.get("Target"))
                if config.get("Type") == "Variable":
                    self.assertRegex(config.get("Target"), r"^REGISTRY_[A-Z0-9_]+$")

    def test_secrets_are_masked_and_empty(self):
        for target in ("REGISTRY_UPSTREAM_TOKEN", "REGISTRY_ADMIN_TOKEN"):
            with self.subTest(setting=target):
                found = [c for c in self.configs if c.get("Target") == target]
                self.assertEqual(len(found), 1)
                self.assertEqual(found[0].get("Mask"), "true")
                self.assertFalse((found[0].text or "").strip(), "a secret has a value in the template")
                self.assertFalse(found[0].get("Default"), "a secret has a default in the template")


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])
