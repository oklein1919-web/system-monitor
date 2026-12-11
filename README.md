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
- [ ] Logging
- [ ] Speichern (CSV)
- [ ] Prüfen und Warnen bei Grenzwerten
- [ ] Startbereich (messen / auswerten)
- [ ] Automatisieren (cron)
- [ ] Bericht mit Diagramm
- [ ] Prognose der Festplattenauslastung

## Technik

- Python 3.14
- psutil, pandas, matplotlib
- cron

