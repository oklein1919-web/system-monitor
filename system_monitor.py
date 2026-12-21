# 1. Importe
import psutil
import os
import logging
from datetime import datetime
import csv 
import sys

# 2. Einstellungen
ORDNERNAME = "logs"
PFAD_LOGGINGDATEI = f"{ORDNERNAME}/system_monitor.log"
MESSORDNER = "data"
PFAD_MESSDATEI = f"{MESSORDNER}/messwerte.csv"
SPALTEN = [ "zeit",
            "cpu", 
            "ram", 
            "festplatte", 
            "netz_gesendet",
            "netz_empfangen",
            ]
GRENZWERT_CPU = 80
GRENZWERT_RAM = 85
GRENZWERT_FESTPLATTE = 90

# 3. Logging einrichten
def logging_einrichten():
    os.makedirs(f"{ORDNERNAME}", exist_ok=True) # Ordner logs/ anlegen, kein Fehler wenn schon da
    logging.basicConfig(
        level=logging.INFO, # erst ab INFO speichern
        filename=PFAD_LOGGINGDATEI, # in diese Datei schreiben
        format=" %(levelname)s %(asctime)s %(message)s", # Level · Zeit · Text
        encoding="utf-8", 
    )


# 4. Ablauf „messen“

# gewünschte Messwerte auslesen
def messen():
    jetzt = datetime.now()
    richtigesFormat = jetzt.strftime("%Y-%m-%d %H:%M:%S")
    gemessene_werte = {
        "zeit": richtigesFormat, # Zeitpunkt der Messung
        "cpu": psutil.cpu_percent(interval=1), # CPU-Auslastung in %
        "ram": psutil.virtual_memory().percent, # belegter RAM in %
        "festplatte": psutil.disk_usage("/").percent, # belegter SSD in %
        "netz_gesendet": psutil.net_io_counters().bytes_sent, # gesendete Daten in Bytes seit hochfahren
        "netz_empfangen": psutil.net_io_counters().bytes_recv # empfangene Daten in Bytes seit hochfahren
    }
    return gemessene_werte

 # Messwerte in CSV speichern
def speichern(gemesseneWerte):
    os.makedirs(f"{MESSORDNER}", exist_ok=True)
    if not os.path.exists(PFAD_MESSDATEI):
        with open(PFAD_MESSDATEI, "w", newline="", encoding="utf-8") as datei:
            schreiber = csv.DictWriter(datei, fieldnames=SPALTEN)   
            schreiber.writeheader()                                 
            schreiber.writerow(gemesseneWerte)                               
    else:
        with open(PFAD_MESSDATEI, "a", newline="", encoding="utf-8") as datei:
            schreiber = csv.DictWriter(datei, fieldnames=SPALTEN)                                                                                         
            schreiber.writerow(gemesseneWerte)

# Messwerte auf Grenzwerte überprüfen
def pruefen(gemesseneWerte):
    if gemesseneWerte["cpu"] > GRENZWERT_CPU:                        
        logging.warning(f"CPU - Wert zu hoch: {gemesseneWerte["cpu"]}%")      
    if gemesseneWerte["ram"] > GRENZWERT_RAM:                        
        logging.warning(f"RAM - Wert zu hoch: {gemesseneWerte["ram"]}%")
    if gemesseneWerte["festplatte"] > GRENZWERT_FESTPLATTE:                        
        logging.warning(f"Festplatte fast voll: {gemesseneWerte["festplatte"]}%")

def messlauf():
    werte = messen()
    logging.info(f" CPU: {werte["cpu"]}, RAM: {werte["ram"]}, SSD: {werte["festplatte"]},  Daten gesendet: {werte["netz_gesendet"]}, Daten empfangen: {werte["netz_empfangen"]}")
    speichern(werte)
    pruefen(werte)
 
# 5. Ablauf „auswerten“

def auswertung():
    pass

# 6. Startbereich
logging_einrichten()

if len(sys.argv) < 2:
    print("Kein Schlagwort mitgegeben")
    logging.error("Fehler: Kein Schlagwort mitgegeben")
elif sys.argv[1] == "messen":
    messlauf()
elif sys.argv[1] == "auswerten":
    auswertung()
else:
    print("Unbekanntes Schlagwort mitgegeben")
    logging.error("Fehler: Unbekanntes Schlagwort mitgegeben")
