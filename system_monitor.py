# 1. Importe
import psutil

# 2. Einstellungen

# 3. Logging einrichten

# 4. Ablauf „messen“

# gewünschte Messwerte auslesen
def messen():
    gemessene_werte = {
        "cpu": psutil.cpu_percent(interval=1), # CPU-Auslastung in %
        "ram": psutil.virtual_memory().percent, # belegter RAM in %
        "festplatte": psutil.disk_usage("/").percent, # belegter SSD in %
        "netz_gesendet": psutil.net_io_counters().bytes_sent, # gesendete Daten in Bytes seit hochfahren
        "netz_empfangen": psutil.net_io_counters().bytes_recv # empfangene Daten in Bytes seit hochfahren
    }
    return gemessene_werte


# 5. Ablauf „auswerten“

# 6. Startbereich

werte = messen()
print("CPU-Auslastung in % : ", werte["cpu"])
print("Belegter Arbeitsspeicher in % : ", werte["ram"])
print("Belegter Festplattenspeicher in % : ", werte["festplatte"])
print("Daten gesendet seit der Laptop hochgefahren ist (in Bytes): ", werte["netz_gesendet"])
print("Daten empfangen seit der Laptop hochgefahren ist (in Bytes): ", werte["netz_empfangen"])
