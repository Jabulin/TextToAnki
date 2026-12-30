# TextToAnki

Jednoduchý Python skript pro převod CSV souborů s kartičkami do balíčků `.apkg`, které lze přímo importovat do aplikace Anki.

## Struktura projektu

```text
TextToAnki/
├── src/
│   └── csv_to_apkg.py       # převodní skript
└── docs/
    ├── csv/                 # vstupní .csv soubory
    └── apkg/                # vygenerované .apkg balíčky
```

## Požadavky a instalace

- Python 3.8+
- Knihovna `genanki`

```bash
pip install genanki
```

## Použití

1. Umístěte zdrojový `.csv` soubor do složky `docs/csv/`.
2. Spusťte skript s názvem tohoto souboru jako argumentem:

```bash
python src/csv_to_apkg.py isa_2026_anki_karticky.csv
```

Příponu `.csv` lze vynechat:

```bash
python src/csv_to_apkg.py isa_2026_anki_karticky
```

Skript vygeneruje výsledný balíček do `docs/apkg/<nazev>.apkg`, který stačí otevřít nebo importovat v Anki (**Soubor → Importovat**).

## Očekávaný formát CSV

Soubor musí být v kódování **UTF-8** (podporován je i UTF-8 s BOM), oddělený čárkami, s hlavičkou obsahující sloupce:

- `Front` – přední strana kartičky (otázka)
- `Back` – zadní strana kartičky (odpověď)
- `Tags` *(volitelný)* – štítky oddělené mezerou (podporuje hierarchické štítky s `::`)

Příklad:

```csv
Front,Back,Tags
ARP (Address Resolution Protocol),"Překládá IPv4 adresu na MAC adresu v lokální síti.",ISA::01_Architektura typ::nazev_na_popis
"Co je to DNS?","Distribuovaný hierarchický jmenný systém pro překlad domén na IP adresy.",ISA::05_DNS
```

## Poznámky

- **Název balíčku** v Anki se automaticky odvodí z názvu CSV souboru (bez přípony).
- **Opakovaný import:** ID balíčku se počítá deterministicky z jeho názvu, takže při úpravě CSV a novém vygenerování `.apkg` se balíček v Anki aktualizuje místo vytváření duplicit.
