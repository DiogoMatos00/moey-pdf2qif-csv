import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal

# "01-02-2025 / 03-02-2025": account (booking) date / value date
DATE_PATTERN = re.compile(r"^(\d{2}-\d{2}-\d{4})\s*/\s*(\d{2}-\d{2}-\d{4})")
# "1.234,56 +" or "12,30 -" (optional euro sign); the whole line must be an amount
AMOUNT_PATTERN = re.compile(r"^€?\s*(\d{1,3}(?:\.\d{3})*|\d+),(\d{2})\s*€?\s*([+-])$")


@dataclass
class Tx:
  date: date
  value_date: date
  description: str
  amount: Decimal
  source: str = ""


def _parse_date(text: str) -> date:
  return datetime.strptime(text, "%d-%m-%Y").date()


def _parse_amount(match: re.Match) -> Decimal:
  whole, cents, sign = match.groups()
  amount = Decimal(f"{whole.replace('.', '')}.{cents}")
  return -amount if sign == "-" else amount


def parse_lines(lines: list[str], source: str = "") -> list[Tx]:
  """Parse the text lines of one statement page into transactions.

  A transaction is a date line, one or more description lines, then an
  amount line. A block without an amount (e.g. cut by the page end) is
  dropped instead of being merged into the next transaction.
  """
  lines = [line.strip() for line in lines]
  txs = []
  i = 0

  while i < len(lines):
    date_match = DATE_PATTERN.match(lines[i])
    if not date_match:
      i += 1
      continue

    account_date, value_date = date_match.groups()
    i += 1

    desc_parts = []
    amount_match = None
    while i < len(lines):
      if DATE_PATTERN.match(lines[i]):
        break
      amount_match = AMOUNT_PATTERN.match(lines[i])
      if amount_match:
        i += 1
        break
      if lines[i]:
        desc_parts.append(lines[i])
      i += 1

    if not amount_match:
      continue

    txs.append(Tx(
      date=_parse_date(account_date),
      value_date=_parse_date(value_date),
      description=" ".join(desc_parts),
      amount=_parse_amount(amount_match),
      source=source,
    ))

  return txs
