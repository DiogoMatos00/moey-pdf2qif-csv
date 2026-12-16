import csv
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from parsers.moey import Tx

HEADER = ["date", "value_date", "description", "amount", "balance", "type", "source"]


def export_csv(txs: list["Tx"], path: str):
  """Write transactions as UTF-8 CSV: ISO dates, dot decimals, signed amounts."""
  with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(HEADER)
    for tx in txs:
      writer.writerow([
        tx.date.isoformat(),
        tx.value_date.isoformat(),
        tx.description,
        f"{tx.amount:.2f}",
        "" if tx.balance is None else f"{tx.balance:.2f}",
        "credit" if tx.amount >= 0 else "debit",
        tx.source,
      ])
