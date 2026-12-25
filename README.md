# home-infra

Aufbau und Doku eines privaten Homelabs: ein Proxmox-Server mit getrennten VMs für Familiendienste, eigene Webseiten, Tests und einen KI-Agenten.

Hier steht nur, **wie** alles aufgebaut ist. Die echten Werte liegen zu Hause im Repo `homelab-privat`.

## Schnellstart

1. [Netzplan](docs/netzplan.md) an das eigene Netz anpassen
2. [Proxmox installieren](proxmox/README.md)

Prüfungen lokal ausführen (Python ab 3.11 und ShellCheck):

```bash
python3 checks/private_data.py
python3 -m unittest discover -s checks
git ls-files -z '*.sh' | xargs -0 shellcheck
```

## Konfiguration

| Vorlage | Echte Datei in `homelab-privat` | Inhalt |
| --- | --- | --- |
| `proxmox/answer.example.toml` | `answer.toml` | Installation des Servers |

## Aufbau

- `proxmox/`: Installationsstick für den Server
- `checks/`: Suche nach privaten Daten, läuft in jedem PR
- `docs/`: Netzplan und Entscheidungen (`adr/`)

## Änderungen

Jede Änderung läuft per Pull Request. Merge nur durch den Besitzer, wenn alle Prüfungen grün sind.

Die Prüfung erkennt IPs, MAC- und Mailadressen, Schlüssel und Adressen unter `home.`. Andere Domains und Namen erkennt sie nicht, darauf musst du selbst achten.
