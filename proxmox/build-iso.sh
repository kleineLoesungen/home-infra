#!/usr/bin/env bash
# Builds an ISO that installs Proxmox VE without screen and keyboard.
# Usage: build-iso.sh PROXMOX_ISO SHA256 ANSWER_TOML OUTPUT_ISO
# The output contains the private values from ANSWER_TOML. Do not share it.
set -euo pipefail

fail() {
  echo "Error: $1" >&2
  exit 1
}

absolute_path() {
  echo "$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
}

sha256_of() {
  # macOS has shasum, Linux has sha256sum.
  if command -v sha256sum >/dev/null; then
    sha256sum "$1" | cut -d' ' -f1
  else
    shasum -a 256 "$1" | cut -d' ' -f1
  fi
}

[[ $# -eq 4 ]] || fail "usage: $0 PROXMOX_ISO SHA256 ANSWER_TOML OUTPUT_ISO"
[[ -f "$1" ]] || fail "ISO not found: $1"
[[ -f "$3" ]] || fail "answer file not found: $3"
[[ ! -e "$4" ]] || fail "output already exists: $4"
if grep -q 'REPLACE_ME\|example\.com\|192\.0\.2\.' "$3"; then
  fail "answer file still contains placeholders"
fi
[[ "$(sha256_of "$1")" == "$2" ]] || fail "checksum of the ISO does not match"

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
iso="$(absolute_path "$1")"
answer="$(absolute_path "$3")"
output="$(absolute_path "$4")"
readonly here iso answer output
readonly image=home-infra-iso-builder

# The Proxmox packages exist for amd64 only, so Apple Silicon needs emulation.
docker build --platform linux/amd64 --tag "$image" "$here"
docker run --rm --platform linux/amd64 \
  --volume "$iso:/in/proxmox.iso:ro" \
  --volume "$answer:/in/answer.toml:ro" \
  --volume "$here/firstboot.sh:/in/firstboot.sh:ro" \
  --volume "$(dirname "$output"):/out" \
  --env "OUTPUT=/out/$(basename "$output")" \
  "$image" bash -euc '
    proxmox-auto-install-assistant validate-answer /in/answer.toml
    proxmox-auto-install-assistant prepare-iso /in/proxmox.iso \
      --fetch-from iso --answer-file /in/answer.toml \
      --on-first-boot /in/firstboot.sh --output "$OUTPUT"
  '
echo "Done: $output"
