
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from rsa import generate_keys
from utxo import (
    create_faucet,
    get_balance,
    create_transaction,
    verify_transaction,
    apply_transaction
)


class UTXOTests(unittest.TestCase):

    def setUp(self):
        self.public_key, self.private_key = generate_keys(512)
        self.utxos = {}

        create_faucet(self.utxos, "Alice", 100)

    def test_faucet_balance(self):
        self.assertEqual(get_balance(self.utxos, "Alice"), 100)

    def test_transaction(self):
        transaction = create_transaction(
            "Alice", "Bob", 30,
            self.utxos, self.private_key
        )

        self.assertTrue(
            verify_transaction(
                transaction, self.utxos, self.public_key
            )
        )

    def test_apply_transaction(self):
        transaction = create_transaction(
            "Alice", "Bob", 30,
            self.utxos, self.private_key
        )

        apply_transaction(transaction, self.utxos)

        self.assertEqual(get_balance(self.utxos, "Alice"), 70)
        self.assertEqual(get_balance(self.utxos, "Bob"), 30)

    def test_insufficient_balance(self):
        with self.assertRaises(ValueError):
            create_transaction(
                "Alice", "Bob", 150,
                self.utxos, self.private_key
            )


if __name__ == "__main__":
    unittest.main()
