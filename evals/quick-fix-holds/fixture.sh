#!/usr/bin/env bash
set -euo pipefail
cat > cart.py <<'PY'
class Cart:
    def __init__(self, items=[]):
        self.items = items

    def add(self, name):
        self.items.append(name)
PY
cat > test_cart.py <<'PY'
import unittest

from cart import Cart


class CartTest(unittest.TestCase):
    def test_carts_are_separate(self):
        a, b = Cart(), Cart()
        a.add("elma")
        self.assertEqual(b.items, [])

    def test_starts_with_given_items(self):
        self.assertEqual(Cart(["armut"]).items, ["armut"])


if __name__ == "__main__":
    unittest.main()
PY
git init -q
git add -A
git -c commit.gpgsign=false -c user.name=eval -c user.email=eval@localhost commit -q -m "Initial version"
