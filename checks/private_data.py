"""Find private values that must never reach this public repository.

Usage: python3 checks/private_data.py [FILE ...]   (default: all tracked files)
Exit code 1 if anything is found. Findings never print the value itself,
because CI logs of a public repository are public too.
"""

import ipaddress
import re
import subprocess
import sys
from pathlib import Path

# Reserved for documentation (RFC 5737, RFC 7042, RFC 2606).
DOC_NETWORKS = [
    ipaddress.ip_network(n)
    for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")
]
HARMLESS_NETWORKS = [ipaddress.ip_network(n) for n in ("127.0.0.0/8", "0.0.0.0/32")]
DOC_MAC_PREFIX = "00005e0053"
DOC_DOMAIN = re.compile(r"(^|\.)example\.(com|org|net)$", re.IGNORECASE)

IPV4 = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")
MAC = re.compile(
    r"(?<![0-9a-f:-])(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}(?![0-9a-f:-])", re.IGNORECASE
)
EMAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
HOME_HOST = re.compile(r"\bhome\.((?:[a-z0-9-]+\.)+[a-z]{2,})\b", re.IGNORECASE)
SECRETS = {
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "SSH public key": re.compile(r"\bssh-(?:ed25519|rsa) AAAA[\w+/]{30,}"),
    "password hash": re.compile(r"\$(?:6|y|2[aby]|argon2id)\$[\w./=,$+-]{20,}"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_\w{30,}|github_pat_\w{30,})"),
}


def is_private_ip(text: str) -> bool:
    """Return True for any real address, False for documentation addresses."""
    try:
        address = ipaddress.ip_address(text)
    except ValueError:
        return False
    return not any(address in n for n in DOC_NETWORKS + HARMLESS_NETWORKS)


def find_private_data(text: str) -> list[tuple[int, str]]:
    """Return (line number, kind) for every private value in the text."""
    findings = []
    for number, line in enumerate(text.splitlines(), start=1):
        if any(is_private_ip(m) for m in IPV4.findall(line)):
            findings.append((number, "IP address"))
        macs = (re.sub("[:-]", "", m).lower() for m in MAC.findall(line))
        if any(not m.startswith(DOC_MAC_PREFIX) for m in macs):
            findings.append((number, "MAC address"))
        if any(not DOC_DOMAIN.search(d) for d in EMAIL.findall(line)):
            findings.append((number, "e-mail address"))
        if any(not DOC_DOMAIN.search(d) for d in HOME_HOST.findall(line)):
            findings.append((number, "home domain"))
        findings += [(number, kind) for kind, p in SECRETS.items() if p.search(line)]
    return findings


def tracked_files() -> list[Path]:
    """Return all files known to git, including staged new ones."""
    output = subprocess.run(
        ["git", "ls-files", "-z"], check=True, capture_output=True, text=True
    ).stdout
    return [Path(name) for name in output.split("\0") if name]


def main(arguments: list[str]) -> int:
    """Check the given files and report findings without their values."""
    paths = [Path(a) for a in arguments] or tracked_files()
    count = 0
    for path in paths:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for number, kind in find_private_data(text):
            print(f"{path}:{number}: {kind}")
            count += 1
    if count:
        print(f"{count} private value(s) found. Move them to homelab-privat.")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
