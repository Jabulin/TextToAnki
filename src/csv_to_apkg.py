import csv
import sys
import zlib
from pathlib import Path

import genanki

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_DIR = BASE_DIR / "docs" / "csv"
APKG_DIR = BASE_DIR / "docs" / "apkg"

MODEL = genanki.Model(
    1607392319,
    "Basic",
    fields=[{"name": "Front"}, {"name": "Back"}],
    templates=[
        {
            "name": "Card 1",
            "qfmt": "{{Front}}",
            "afmt": '{{FrontSide}}<hr id="answer">{{Back}}',
        }
    ],
)


def csv_to_apkg(csv_filename: str) -> Path:
    filename = Path(csv_filename).name
    if not filename.endswith(".csv"):
        filename += ".csv"

    csv_path = CSV_DIR / filename
    if not csv_path.is_file():
        raise FileNotFoundError(f"Soubor nenalezen: {csv_path}")

    deck_name = csv_path.stem
    deck_id = (1 << 30) | (zlib.crc32(deck_name.encode("utf-8")) & 0x3FFFFFFF)
    deck = genanki.Deck(deck_id, deck_name)

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        for raw_row in csv.DictReader(f):
            row = {k.strip().lower(): (v or "").strip() for k, v in raw_row.items() if k}
            front = row.get("front", "")
            back = row.get("back", "")
            tags = row.get("tags", "").split()
            if not front and not back:
                continue
            deck.add_note(genanki.Note(model=MODEL, fields=[front, back], tags=tags))

    APKG_DIR.mkdir(parents=True, exist_ok=True)
    output_path = APKG_DIR / f"{deck_name}.apkg"
    genanki.Package(deck).write_to_file(str(output_path))
    return output_path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Použití: python {Path(sys.argv[0]).name} <nazev_souboru.csv>")
        sys.exit(1)

    output = csv_to_apkg(sys.argv[1])
    print(f"Vytvořeno: {output}")
