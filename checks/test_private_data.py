"""Tests for private_data. Bad samples are assembled so this file stays clean."""

import tomllib
import unittest
from pathlib import Path

from private_data import find_private_data

ROOT = Path(__file__).parent.parent


def kinds(text):
    return [kind for _, kind in find_private_data(text)]


class FindPrivateDataTest(unittest.TestCase):
    def test_reports_home_network_address(self):
        self.assertEqual(
            kinds("ip = " + ".".join(["192", "168", "2", "10"])), ["IP address"]
        )

    def test_reports_public_address(self):
        self.assertEqual(kinds(".".join(["8", "8", "4", "4"]) + "/24"), ["IP address"])

    def test_accepts_documentation_and_loopback_addresses(self):
        self.assertEqual(kinds("192.0.2.10/24 127.0.0.1 0.0.0.0"), [])

    def test_accepts_version_numbers(self):
        self.assertEqual(kinds("version 9.2-1 and 1.12.3"), [])

    def test_reports_mac_address(self):
        self.assertEqual(
            kinds(":".join(["a4", "bb", "6d", "01", "02", "03"])), ["MAC address"]
        )

    def test_accepts_documentation_mac_address(self):
        self.assertEqual(kinds("00:00:5e:00:53:01"), [])

    def test_reports_real_mail_address_only(self):
        self.assertEqual(kinds("me" + "@" + "mail.de"), ["e-mail address"])
        self.assertEqual(kinds("admin@example.com"), [])

    def test_reports_real_home_domain_only(self):
        self.assertEqual(kinds("photos.home." + "mydomain.de"), ["home domain"])
        self.assertEqual(kinds("photos.home.example.com"), [])

    def test_reports_secrets(self):
        self.assertEqual(
            kinds("-----BEGIN OPENSSH " + "PRIVATE KEY-----"), ["private key"]
        )
        self.assertEqual(kinds("$y$" + "j9T$" + "a" * 40), ["password hash"])
        self.assertEqual(kinds("ssh-ed25519 " + "AAAA" + "C3" * 20), ["SSH public key"])
        self.assertEqual(kinds("ghp_" + "a" * 36), ["GitHub token"])

    def test_reports_line_number(self):
        self.assertEqual(find_private_data("ok\nme" + "@" + "mail.de")[0][0], 2)


class AnswerTemplateTest(unittest.TestCase):
    def test_template_is_valid_toml_and_has_only_placeholders(self):
        text = (ROOT / "proxmox/answer.example.toml").read_text(encoding="utf-8")
        answer = tomllib.loads(text)
        self.assertEqual(answer["global"]["root-password-hashed"], "REPLACE_ME")
        self.assertEqual(answer["first-boot"]["source"], "from-iso")


if __name__ == "__main__":
    unittest.main()
