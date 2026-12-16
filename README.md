# moey-pdf2csv

### 🇵🇹 Português

Converte extratos bancários em PDF do banco moey! para CSV (ou QIF), para importar em ferramentas financeiras como o [Firefly III](https://www.firefly-iii.org/) ou o [Actual Budget](https://actualbudget.org/).

## Uso

1. Instalar as dependências: `pip install -r requirements.txt`.
2. Copiar o(s) extrato(s) em PDF para a pasta `in`, na raiz do projeto.
3. Correr `python3 script.py`. Opções:
   - `--merge` junta todos os extratos num só ficheiro (`out/merged.csv`), ordenado por data;
   - `--format qif` gera QIF em vez de CSV;
   - `--in <pasta>` / `--out <pasta>` mudam as pastas de entrada e saída.
4. O resultado fica na pasta `out`.

### 🇬🇧 English

Converts PDF bank statements from the moey! bank to CSV (or QIF), for importing into finance tools such as [Firefly III](https://www.firefly-iii.org/) or [Actual Budget](https://actualbudget.org/).

## Usage

1. Install the dependencies: `pip install -r requirements.txt`.
2. Copy the PDF statement(s) to the `in` folder, in the project's root.
3. Run `python3 script.py`. Options:
   - `--merge` writes all statements into one file (`out/merged.csv`), sorted by date;
   - `--format qif` writes QIF instead of CSV;
   - `--in <folder>` / `--out <folder>` change the input and output folders.
4. The result is in the `out` folder.

## CSV format

UTF-8, comma-separated, with a header row:

| column | example | notes |
|---|---|---|
| `date` | `2025-02-01` | booking date (ISO 8601) |
| `value_date` | `2025-02-03` | value date (ISO 8601) |
| `description` | `COMPRA CONTINENTE LISBOA` | multi-line descriptions are joined |
| `amount` | `-1234.56` | signed, dot as decimal separator |
| `type` | `debit` | `debit` or `credit` |
| `source` | `extrato-2025-02.pdf` | the PDF the transaction came from |

The `in/` and `out/` folders are ignored by git, so statements are never committed.
