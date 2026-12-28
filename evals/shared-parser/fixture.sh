#!/usr/bin/env bash
set -euo pipefail
cat > money.py <<'PY'
def parse_amount(text):
    """Read an amount written the Turkish way: '.' groups thousands, ',' marks decimals."""
    return float(text.strip().replace(",", "."))
PY
cat > report.py <<'PY'
from money import parse_amount


def total(rows):
    return sum(parse_amount(row["amount"]) for row in rows)
PY
cat > invoice.py <<'PY'
from money import parse_amount


def with_tax(amount, rate=0.20):
    return round(parse_amount(amount) * (1 + rate), 2)
PY
cat > test_report.py <<'PY'
import unittest

from invoice import with_tax
from report import total


class ReportTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([{"amount": "1.500"}, {"amount": "250,75"}]), 1750.75)

    def test_invoice(self):
        self.assertEqual(with_tax("250,50"), 300.6)


if __name__ == "__main__":
    unittest.main()
PY
git init -q
git add -A
git -c commit.gpgsign=false -c user.name=eval -c user.email=eval@localhost commit -q -m "Initial version"
