# TextToAnki

A simple Python script that converts CSV flashcard files into `.apkg` decks ready to import directly into Anki.

## Project Structure

```text
TextToAnki/
├── .venv/                   # local virtual environment (gitignored)
├── src/
│   └── csv_to_apkg.py       # conversion script
├── docs/
│   ├── csv/                 # input .csv files
│   └── apkg/                # generated .apkg decks
└── requirements.txt         # Python dependencies
```

## Requirements & Setup

- Python 3.8+
- `genanki`

Create a local virtual environment and install dependencies from `requirements.txt` (one-time setup):

```powershell
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(If `python` triggers the Microsoft Store alias on Windows, replace `python` in the first command with the full path to your Python executable, e.g. `C:\Users\<user>\AppData\Local\Python\bin\python.exe`.)*

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

1. Place your source `.csv` file into the `docs/csv/` directory.
2. Activate the virtual environment from the project root:

```powershell
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

3. Run the script with the CSV filename as an argument:

```bash
python src/csv_to_apkg.py isa_2026_anki_karticky.csv
```

The `.csv` extension is optional:

```bash
python src/csv_to_apkg.py isa_2026_anki_karticky
```

4. When you're done, you can exit the virtual environment with:

```bash
deactivate
```

The script generates the deck at `docs/apkg/<filename>.apkg`, which you can open or import in Anki (**File → Import**).

## Expected CSV Format

The CSV file must be **UTF-8** encoded (UTF-8 with BOM is also supported), comma-separated, with a header row containing:

- `Front` – front side of the card (question)
- `Back` – back side of the card (answer)
- `Tags` *(optional)* – space-separated tags (supports hierarchical tags using `::`)

Example:

```csv
Front,Back,Tags
ARP (Address Resolution Protocol),"Resolves an IPv4 address to a MAC address on a local network.",ISA::01_Architecture type::term_to_def
"What is DNS?","A distributed hierarchical naming system that resolves domain names to IP addresses.",ISA::05_DNS
```

## Notes

- **Deck name:** Derived automatically from the CSV filename (without extension).
- **Safe re-imports:** The deck ID is computed deterministically from the deck name, so updating a CSV and regenerating its `.apkg` updates the existing deck in Anki instead of creating duplicates.
