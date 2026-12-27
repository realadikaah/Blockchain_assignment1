
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from rsa import generate_keys
from utxo import create_faucet, create_transaction
from verification import (
    verify_no_double_spending,
    verify_balances,
    verify_validator,
    verify_block,
    full_verification
)


class VerificationTests(unittest.TestCase):

    def setUp(self):
        self.public_key, self.private_key = generate_keys(512)

        self.utxos = {}
        create_faucet(self.utxos, "Alice", 100)

        self.transaction = create_transaction(
            "Alice", "Bob", 30,
            self.utxos, self.private_key
        )

    def test_no_double_spending(self):
        self.assertTrue(
            verify_no_double_spending(
                [self.transaction], self.utxos
            )
        )

    def test_double_spending(self):
        transactions = [
            self.transaction,
            self.transaction
        ]

        self.assertFalse(
            verify_no_double_spending(
                transactions, self.utxos
            )
        )

    def test_balances(self):
        self.assertTrue(verify_balances(self.utxos))

    def test_invalid_balance(self):
        self.utxos["bad"] = {
            "owner": "Alice",
            "amount": -10
        }

        self.assertFalse(verify_balances(self.utxos))

    def test_validator(self):
        stakes = {"Alice": 50}

        self.assertTrue(verify_validator("Alice", stakes))
        self.assertFalse(verify_validator("Bob", stakes))

    def test_block(self):
        block = {"previous_hash": "abc123"}

        self.assertTrue(verify_block(block, "abc123"))
        self.assertFalse(verify_block(block, "wrong"))

    def test_full_verification(self):
        stakes = {"Alice": 50}

        result = full_verification(
            [self.transaction],
            self.utxos,
            self.public_key,
            "Alice",
            stakes
        )

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
