# 0002: Proxmox mit vier VMs

**Kontext:** Auf einem Server laufen Familiendaten, öffentliche Webseiten, ungeprüfter KI-Code und ein KI-Agent.

**Entscheidung:** Proxmox VE mit vier VMs, getrennt nach Vertrauen: `intern`, `public`, `staging` und `hermes`. Die Proxmox-Firewall regelt, wer wen erreicht.

**Konsequenzen:**

- Ein Einbruch in `public` oder `staging` erreicht keine Familiendaten.
- `intern` darf zu `public` und `staging`, umgekehrt nicht.
- Vier Betriebssysteme brauchen Updates statt einem.
