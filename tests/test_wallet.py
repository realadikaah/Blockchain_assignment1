
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from wallet import create_wallet, load_wallet, get_public_key, get_private_key


class WalletTests(unittest.TestCase):

    def setUp(self):
        os.makedirs("wallets", exist_ok=True)
        self.path = "wallets/testalice.json"

        if os.path.exists(self.path):
            os.remove(self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_create_wallet(self):
        wallet = create_wallet("TestAlice")
        self.assertEqual(wallet["name"], "TestAlice")

    def test_load_wallet(self):
        create_wallet("TestAlice")
        wallet = load_wallet("TestAlice")
        self.assertEqual(wallet["name"], "TestAlice")

    def test_keys(self):
        create_wallet("TestAlice")

        public_key = get_public_key("TestAlice")
        private_key = get_private_key("TestAlice")

        self.assertEqual(public_key[1], private_key[1])

    def test_missing_wallet(self):
        with self.assertRaises(ValueError):
            load_wallet("UnknownUser")


if __name__ == "__main__":
    unittest.main()
