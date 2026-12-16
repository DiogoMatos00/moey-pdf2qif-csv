import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal

# "01/02/2025  /  03/02/2025" (or with dashes): account (booking) date / value date
DATE_PATTERN = re.compile(r"^(\d{2}[-/]\d{2}[-/]\d{4})\s*/\s*(\d{2}[-/]\d{2}[-/]\d{4})")
_NUMBER = r"€?\s*(\d{1,3}(?:\.\d{3})*|\d+),(\d{2})\s*€?"
# "1.234,56 +" or "12,30  -"; the whole line must be an amount
AMOUNT_PATTERN = re.compile(rf"^{_NUMBER}\s*([+-])$")
# "1.234,56": the running balance printed right after the amount
BALANCE_PATTERN = re.compile(rf"^{_NUMBER}$")


@dataclass
class Tx:
  date: date
  value_date: date
  description: str
  amount: Decimal
  balance: Decimal | None = None
  source: str = ""


def _parse_date(text: str) -> date:
  return datetime.strptime(text.replace("/", "-"), "%d-%m-%Y").date()


def _parse_number(whole: str, cents: str) -> Decimal:
  return Decimal(f"{whole.replace('.', '')}.{cents}")


def _parse_amount(match: re.Match) -> Decimal:
  whole, cents, sign = match.groups()
  amount = _parse_number(whole, cents)
  return -amount if sign == "-" else amount


def parse_lines(lines: list[str], source: str = "") -> list[Tx]:
  """Parse the text lines of one statement page into transactions.

  A transaction is a date line, one or more description lines, an amount
  line and, optionally, a balance line. A block without an amount (e.g. cut
  by the page end) is dropped instead of being merged into the next one.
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

    balance = None
    if i < len(lines):
      balance_match = BALANCE_PATTERN.match(lines[i])
      if balance_match:
        balance = _parse_number(*balance_match.groups())
        i += 1

    txs.append(Tx(
      date=_parse_date(account_date),
      value_date=_parse_date(value_date),
      description=re.sub(r"\s+", " ", " ".join(desc_parts)),
      amount=_parse_amount(amount_match),
      balance=balance,
      source=source,
    ))

  return txs
