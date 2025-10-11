import os
import re
import sys
from pymupdf import pymupdf, Page, Document
from dataclasses import dataclass
from parsers.qif import export_qif
from pathlib import Path

@dataclass
class Tx:
  date: str
  description: str
  amount: float

DATE_PATTERN = re.compile(r"(\d{2}-\d{2}-\d{4})\s*/\s*(\d{2}-\d{2}-\d{4})")
AMOUNT_PATTERN = re.compile(r"(.+?)\s*(\+|-)")

def parse_page(page: Page) -> list[Tx]:
  lines = [l.strip() for l in page.get_text().splitlines()]
  txs = []
  i = 0
  
  while i < len(lines):
    date_match = re.match(DATE_PATTERN, lines[i])

    if not date_match:
      i += 1
      continue

    account_date, _ = date_match.groups()
    i += 1
    
    desc = lines[i]
    i += 1

    while True:
      amount_match = re.match(AMOUNT_PATTERN, lines[i])

      if amount_match:
        break
      
      desc += " " + lines[i]
      i += 1

    amount_match = re.match(AMOUNT_PATTERN, lines[i])

    if not amount_match:
      i += 1
      continue

    raw_amount, sign = amount_match.groups()
    amount = float(raw_amount.replace(".", "").replace(",", "."))

    if sign == "-":
      amount = -amount

    txs.append(Tx(account_date, desc.strip(), amount))
    i += 1

  return txs


def parse_doc(doc: Document) -> list[Tx]:
  txs = []
  for page in doc:
    txs.extend(parse_page(page))
  return txs

def main():
  txs = []
  os.makedirs("out", exist_ok=True)

  for f_path in Path("in").glob("*.pdf"):
    try:
      with pymupdf.open(f_path) as doc:
        f_txs = parse_doc(doc)
      
      if "--merge" in sys.argv:
        txs.extend(f_txs)
      else:
        out_path = f"out/{f_path.stem}.qif"
        export_qif(f_txs, out_path)
        print(f"✅ Exported {out_path}!")

    except Exception as e:
      print(f"Skipped {f_path}: {e}")

  if "--merge" in sys.argv:
    export_qif(txs, "out/merged.qif")
    print("✅ Exported out/merged.qif!")

if __name__ == "__main__":
  main()