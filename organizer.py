import os
import shutil
import sys

ordner_mapping = {
    "Bilder": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Dokumente": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Musik": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Archive": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".php"],
    "Sonstiges": []
}

def get_ordner(dateiname):
    ext = os.path.splitext(dateiname)[1].lower()
    for ordner, extensions in ordner_mapping.items():
        if ext in extensions:
            return ordner
    return "Sonstiges"

def organize(pfad):
    if not os.path.isdir(pfad):
        print(f"Fehler: '{pfad}' ist kein gueltiger Ordner")
        return

    dateien = [f for f in os.listdir(pfad) if os.path.isfile(os.path.join(pfad, f))]

    if len(dateien) == 0:
        print("Keine Dateien zum Sortieren gefunden.")
        return

    verschoben = 0
    for datei in dateien:
        ziel_ordner = get_ordner(datei)
        ziel_pfad = os.path.join(pfad, ziel_ordner)

        if not os.path.exists(ziel_pfad):
            os.makedirs(ziel_pfad)

        quelle = os.path.join(pfad, datei)
        ziel = os.path.join(ziel_pfad, datei)

        # wenn datei schon existiert im zielordner, nummer anhaengen
        if os.path.exists(ziel):
            name, ext = os.path.splitext(datei)
            counter = 1
            while os.path.exists(ziel):
                ziel = os.path.join(ziel_pfad, f"{name}_{counter}{ext}")
                counter += 1

        shutil.move(quelle, ziel)
        verschoben += 1
        print(f"  {datei} -> {ziel_ordner}/")

    print(f"\nFertig! {verschoben} Dateien sortiert.")

def main():
    if len(sys.argv) < 2:
        print("Benutzung: python organizer.py <ordner-pfad>")
        print("Beispiel:  python organizer.py ~/Downloads")
        sys.exit(1)

    pfad = sys.argv[1]
    print(f"Sortiere Dateien in: {pfad}\n")
    organize(pfad)

if __name__ == "__main__":
    main()
