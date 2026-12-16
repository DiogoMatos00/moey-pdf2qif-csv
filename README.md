# moey-pdf2qif-csv

💸 Converts **moey!** bank statements from PDF to **CSV** (or QIF), ready to import into personal finance tools such as [Firefly III](https://www.firefly-iii.org/) or [Actual Budget](https://actualbudget.org/).

🇬🇧 [English](#english) · 🇵🇹 [Português](#português)

> Based on [**moey-pdf2qif**](https://github.com/aquelemiguel/moey-pdf2qif) by [Miguel Mano (@aquelemiguel)](https://github.com/aquelemiguel). See [Credits](#credits).

---

## English

### Features

- Reads every transaction from one or more moey! PDF statements.
- Writes a clean CSV: ISO dates, signed amounts, running balance, booking **and** value date, debit/credit type and the source file.
- `--merge` combines several statements into one file, sorted by date.
- QIF output is still available with `--format qif`.
- **Runs fully offline:** your statements never leave your machine.

### Requirements

- Python 3.10 or newer
- [PyMuPDF](https://pymupdf.readthedocs.io/) (installed below)

### Installation

```sh
git clone https://github.com/DiogoMatos00/moey-pdf2qif-csv.git
cd moey-pdf2qif-csv
pip install -r requirements.txt
```

### Usage

1. Download your statement(s) from the moey! app as PDF.
2. Copy them into the `in/` folder.
3. Run:

   ```sh
   python3 script.py
   ```

4. Find the result in the `out/` folder: one `.csv` per PDF.

#### Options

| Option | Description | Default |
|---|---|---|
| `--merge` | Write all statements into a single `out/merged.csv`, sorted by date | off |
| `--format csv\|qif` | Output format | `csv` |
| `--in <folder>` | Folder with the PDF statements | `in` |
| `--out <folder>` | Folder for the output files | `out` |

Examples:

```sh
python3 script.py --merge                 # one CSV with every statement
python3 script.py --format qif            # QIF instead of CSV
python3 script.py --in ~/Downloads --out ~/finance
```

The script exits with a non-zero code if no PDFs are found or a file can't be read, so it can be used in other scripts.

### CSV format

UTF-8, comma-separated, with a header row:

| Column | Example | Notes |
|---|---|---|
| `date` | `2025-02-01` | Booking date (ISO 8601) |
| `value_date` | `2025-02-03` | Value date (ISO 8601) |
| `description` | `COMPRA CONTINENTE LISBOA` | Multi-line descriptions are joined into one line |
| `amount` | `-1234.56` | Signed, dot as decimal separator |
| `balance` | `1987.70` | Account balance after the transaction, as printed on the statement |
| `type` | `debit` | `debit` or `credit` |
| `source` | `extrato-2025-02.pdf` | The PDF the transaction came from |

### Privacy

- Conversion is 100% local: no network calls, no telemetry.
- `in/` and `out/` are ignored by git, so statements and converted files are never committed by accident.

---

## Português

### Funcionalidades

- Lê todos os movimentos de um ou mais extratos moey! em PDF.
- Gera um CSV limpo: datas ISO, valores com sinal, saldo, data de movimento **e** data valor, tipo débito/crédito e o ficheiro de origem.
- `--merge` junta vários extratos num só ficheiro, ordenado por data.
- Continua a ser possível gerar QIF com `--format qif`.
- **Funciona totalmente offline:** os extratos nunca saem do teu computador.

### Requisitos

- Python 3.10 ou superior
- [PyMuPDF](https://pymupdf.readthedocs.io/) (instalado abaixo)

### Instalação

```sh
git clone https://github.com/DiogoMatos00/moey-pdf2qif-csv.git
cd moey-pdf2qif-csv
pip install -r requirements.txt
```

### Uso

1. Descarregar o(s) extrato(s) em PDF na app moey!.
2. Copiá-los para a pasta `in/`.
3. Correr:

   ```sh
   python3 script.py
   ```

4. O resultado fica na pasta `out/`: um `.csv` por cada PDF.

#### Opções

| Opção | Descrição | Por omissão |
|---|---|---|
| `--merge` | Junta todos os extratos num único `out/merged.csv`, ordenado por data | desligado |
| `--format csv\|qif` | Formato de saída | `csv` |
| `--in <pasta>` | Pasta com os extratos em PDF | `in` |
| `--out <pasta>` | Pasta para os ficheiros gerados | `out` |

### Formato do CSV

UTF-8, separado por vírgulas, com cabeçalho: `date` (data de movimento), `value_date` (data valor), `description`, `amount` (com sinal, ponto decimal), `balance` (saldo após o movimento), `type` (`debit`/`credit`) e `source` (PDF de origem). Detalhes na [tabela em inglês](#csv-format).

### Privacidade

- A conversão é 100% local: sem chamadas à rede nem telemetria.
- As pastas `in/` e `out/` são ignoradas pelo git, por isso os extratos nunca são publicados por engano.

---

## Credits

This project is a fork of [**moey-pdf2qif**](https://github.com/aquelemiguel/moey-pdf2qif), created by [Miguel Mano (@aquelemiguel)](https://github.com/aquelemiguel), who wrote the original moey! statement parser and QIF export. This fork adds CSV export, more robust parsing and the command-line options above. Thank you, Miguel! 🙏

Este projeto é um fork do [**moey-pdf2qif**](https://github.com/aquelemiguel/moey-pdf2qif), criado por [Miguel Mano (@aquelemiguel)](https://github.com/aquelemiguel), autor do parser original dos extratos moey! e da exportação para QIF.

*moey! is a trademark of its owner. This project is not affiliated with or endorsed by moey!.*
