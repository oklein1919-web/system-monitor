# system-monitor

Automatisiertes System-Monitoring in Python.

# Funktionalitäten:

- Misst regelmäßig CPU, Arbeitsspeicher, Festplatte und Netzwerkverkehr
- warnt bei Grenzwerten
- prognostiziert die Festplattenauslastung
- und erstellt automatisch Berichte mit Diagrammen
- Überwacht den Rechner, auf dem es läuft: zunächst meinen Mac, später optional eine Linux-VM oder einen Cloud-Server

## Roadmap

- [x] Setup (Repository, virtuelle Umgebung, Abhängigkeiten)
- [x] Messen (CPU, RAM, Festplatte, Netzwerk)
- [x] Logging
- [x] Speichern (CSV)
- [x] Prüfen und Warnen bei Grenzwerten
- [x] Startbereich (messen / auswerten)
- [x] Automatisieren (cron)
- [ ] Bericht mit Diagramm
- [ ] Prognose der Festplattenauslastung

## Technik

- Python 3.14
- psutil, pandas, matplotlib
- cron

## Hinzufügen des Weckers (cron)

**messen:**

cron startet das Programm automatisch alle 5 Minuten mit `messen`.

1. crontab öffnen:

```bash
EDITOR="nano -w" crontab -e
```

2. Diese Zeile einfügen (`/PFAD/ZUM/PROJEKT` durch den eigenen Projektpfad ersetzen, z. B. mit `pwd` herausfinden):

```bash
*/5 * * * * cd /PFAD/ZUM/PROJEKT && .venv/bin/python system_monitor.py messen
```

3. Speichern mit `Ctrl + O` → `Enter`, schließen mit `Ctrl + X`

4. Prüfen:

```bash
crontab -l
```

**Hinweis macOS:** cron braucht Festplattenvollzugriff:
Systemeinstellungen → Datenschutz & Sicherheit → Festplattenvollzugriff → `+` → `/usr/sbin/cron`





