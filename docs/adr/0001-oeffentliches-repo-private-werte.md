# 0001: Aufbau öffentlich, Werte privat

**Kontext:** Änderungen sollen per Pull Request laufen, auch von Agents. GitHub schützt `main` in privaten Repos nur im bezahlten Tarif.

**Entscheidung:** Dieses Repo ist öffentlich und enthält nur den Aufbau. Domain, IPs, MAC-Adressen und Zugangsdaten liegen in `homelab-privat` auf dem NAS.

**Konsequenzen:**

- `main` lässt sich kostenlos sperren, und Agents können PRs aus einem Fork vorschlagen.
- Jeder kann den Aufbau sehen. `checks/private_data.py` sucht deshalb in jedem PR nach privaten Werten.
- `homelab-privat` hat keine Kopie auf GitHub und muss ins Backup.
- Braucht ein Dienst einen neuen Wert, wird er zuerst zu Hause eingetragen und dann der PR gemergt.
