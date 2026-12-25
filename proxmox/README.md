# Proxmox installieren

Baut einen USB-Stick, der Proxmox VE 9 ohne Bildschirm und Tastatur installiert.

> **Achtung:** Die Installation löscht die angegebenen Platten ohne Rückfrage.

Voraussetzungen: Docker und das Repo `homelab-privat`.

1. ISO von <https://enterprise.proxmox.com/iso> laden und die dort genannte SHA256-Prüfsumme notieren.
2. `answer.example.toml` als `answer.toml` nach `homelab-privat` kopieren und alle Werte ersetzen.
3. ISO bauen:

   ```bash
   ./proxmox/build-iso.sh ~/Downloads/proxmox-ve.iso PRÜFSUMME \
     ../homelab-privat/answer.toml ../homelab-privat/proxmox-auto.iso
   ```

4. ISO auf den Stick schreiben, zum Beispiel mit balenaEtcher. Danach die ISO-Datei löschen, denn sie enthält deine Werte.
5. Vom Stick starten. Die automatische Installation beginnt nach 10 Sekunden.
6. Nach dem Neustart Stick abziehen und mit `ssh root@SERVER-IP` anmelden. Ist `firstboot.sh` fertig, einmal neu starten:

   ```bash
   journalctl -u 'proxmox-first-boot*'
   ```

`firstboot.sh` erlaubt SSH nur noch per Schlüssel, stellt auf die kostenlosen Paketquellen um und spielt Updates ein. Die Firewall richtest du danach von Hand ein.
