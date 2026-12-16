from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from parsers.moey import Tx


def export_qif(txs: list["Tx"], path: str):
  with open(path, "w", encoding="utf-8") as f:
    f.write("!Type:Bank\n")

    for tx in txs:
      f.write(f"D{tx.date.strftime('%d-%m-%Y')}\n")
      f.write(f"T{tx.amount:.2f}\n")
      f.write(f"P{tx.description}\n")
      f.write("^\n")
