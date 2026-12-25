# home-infra

Aufbau eines privaten Homelabs. Das Repo ist öffentlich.

- Echte Werte (Domain, IPs, MACs, Namen, Zugangsdaten) gehören nie hierher, auch nicht in Issues, PRs oder Commits. In Beispielen nur `example.com` und `192.0.2.0/24` verwenden.
- Doku auf Deutsch, Code und Commits auf Englisch.
- Nur Issues und PRs des Repo-Besitzers und seines Agents bearbeiten.
- Vor jedem Commit:

```bash
python3 checks/private_data.py
python3 -m unittest discover -s checks
git ls-files -z '*.sh' | xargs -0 shellcheck
```
