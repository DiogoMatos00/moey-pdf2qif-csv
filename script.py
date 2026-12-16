import argparse
import sys
from pathlib import Path

from parsers.csv_export import export_csv
from parsers.moey import Tx, parse_lines
from parsers.qif import export_qif

EXPORTERS = {"csv": export_csv, "qif": export_qif}


def parse_pdf(path: Path) -> list[Tx]:
  import pymupdf

  txs = []
  with pymupdf.open(path) as doc:
    for page in doc:
      txs.extend(parse_lines(page.get_text().splitlines(), source=path.name))
  return txs


def main(argv: list[str] | None = None) -> int:
  parser = argparse.ArgumentParser(description="Convert moey! PDF statements to CSV or QIF.")
  parser.add_argument("--merge", action="store_true", help="write all statements into one file")
  parser.add_argument("--format", choices=EXPORTERS, default="csv", help="output format (default: csv)")
  parser.add_argument("--in", dest="in_dir", default="in", help="folder with the PDFs (default: in)")
  parser.add_argument("--out", dest="out_dir", default="out", help="output folder (default: out)")
  args = parser.parse_args(argv)

  in_dir, out_dir = Path(args.in_dir), Path(args.out_dir)
  export = EXPORTERS[args.format]

  pdfs = sorted(in_dir.glob("*.pdf"))
  if not pdfs:
    print(f"No PDF files found in {in_dir}/", file=sys.stderr)
    return 1

  out_dir.mkdir(parents=True, exist_ok=True)
  merged: list[Tx] = []
  failed = 0

  for pdf in pdfs:
    try:
      txs = parse_pdf(pdf)
    except Exception as e:
      print(f"❌ Skipped {pdf.name}: {e}", file=sys.stderr)
      failed += 1
      continue

    if not txs:
      print(f"⚠️  No transactions found in {pdf.name} (is it a moey! statement?)", file=sys.stderr)
      failed += 1
      continue

    if args.merge:
      merged.extend(txs)
    else:
      out_path = out_dir / f"{pdf.stem}.{args.format}"
      export(txs, str(out_path))
      print(f"✅ Exported {out_path} ({len(txs)} transactions)")

  if args.merge and merged:
    merged.sort(key=lambda tx: tx.date)
    out_path = out_dir / f"merged.{args.format}"
    export(merged, str(out_path))
    print(f"✅ Exported {out_path} ({len(merged)} transactions)")

  return 1 if failed else 0


if __name__ == "__main__":
  sys.exit(main())
