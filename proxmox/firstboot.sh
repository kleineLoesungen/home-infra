#!/usr/bin/env bash
# Runs once as root after the unattended installation (Proxmox VE 9, Debian 13).
# Log: journalctl -u 'proxmox-first-boot*'
# The firewall is left out on purpose: a mistake there locks you out.
set -euo pipefail

readonly SOURCES=/etc/apt/sources.list.d

use_free_repositories() {
  # The enterprise repositories need a subscription and make apt fail without one.
  local name
  for name in pve-enterprise ceph; do
    if [[ -f "$SOURCES/$name.sources" ]]; then
      mv "$SOURCES/$name.sources" "$SOURCES/$name.sources.disabled"
    fi
  done
  cat >"$SOURCES/pve-no-subscription.sources" <<'EOF'
Types: deb
URIs: http://download.proxmox.com/debian/pve
Suites: trixie
Components: pve-no-subscription
Signed-By: /usr/share/keyrings/proxmox-archive-keyring.gpg
EOF
}

install_updates() {
  export DEBIAN_FRONTEND=noninteractive
  apt-get update
  apt-get -y dist-upgrade
}

allow_ssh_keys_only() {
  # Without a key this would lock everybody out of SSH.
  if ! grep -q '^ssh-' /root/.ssh/authorized_keys; then
    echo "No SSH key found, keeping password login" >&2
    return
  fi
  cat >/etc/ssh/sshd_config.d/10-keys-only.conf <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin prohibit-password
EOF
  sshd -t
  systemctl reload ssh
}

# SSH first, so that a failing download does not leave password login enabled.
allow_ssh_keys_only
use_free_repositories
install_updates
echo "First boot finished. Reboot once to use the new kernel."
