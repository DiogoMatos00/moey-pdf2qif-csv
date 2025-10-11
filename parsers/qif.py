from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from script import Tx

def export_qif(txs: list["Tx"], path: str):
  with open(path, "w", encoding="utf-8") as f:
    f.write("!Type:Bank\n")

    for tx in txs:
      f.write(f"D{tx.date}\n")
      f.write(f"T{tx.amount}\n")
      f.write(f"P{tx.description}\n")
      f.write("^\n")