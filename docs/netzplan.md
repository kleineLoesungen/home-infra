# Netzplan

Acht feste Adressen reichen für den Start. Hier steht nur die letzte Stelle, der Rest des Netzes steht in `homelab-privat`.

| Endung | Gerät | Name |
| --- | --- | --- |
| .1 | Router | |
| .10 | Proxmox-Server | `pve` |
| .11 | NAS | `nas` |
| .12 | Pi-hole 1 | `dns1` |
| .13 | Pi-hole 2 | `dns2` |
| .20 | VM intern | `intern` |
| .21 | VM hermes | `hermes` |
| .22 | VM staging | `staging` |
| .23 | VM public | `public` |
| .30 bis .39 | frei für Smarthome | |
| .100 bis .199 | automatisch per DHCP | |

## Namen

- Alle Dienste liegen direkt unter `*.home.example.com`, zum Beispiel `fotos.home.example.com`.
- Staging bekommt ein Suffix: `flowy-staging.home.example.com`.
- So genügt ein Wildcard-Zertifikat. Ein Wildcard gilt nur für eine Ebene, deshalb keine weiteren Punkte vor `home`.
- Der Wildcard zeigt auf `intern`. Nur Geräte, die direkt erreichbar sein müssen, bekommen eigene DNS-Einträge.
