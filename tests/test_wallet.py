import os
import unittest

from src.wallet import create_wallet, load_wallet, get_public_key, get_private_key


class WalletTests(unittest.TestCase):

    def setUp(self):
        self.wallet_path = "wallets/testalice.json"
        if os.path.exists(self.wallet_path):
            os.remove(self.wallet_path)

    def tearDown(self):
        if os.path.exists(self.wallet_path):
            os.remove(self.wallet_path)

    def test_create_wallet(self):
        wallet = create_wallet("TestAlice")
        self.assertIsNotNone(wallet)

    def test_load_wallet(self):
        create_wallet("TestAlice")
        wallet = load_wallet("TestAlice")
        self.assertIsNotNone(wallet)

    def test_keys(self):
        create_wallet("TestAlice")
        public_key = get_public_key("TestAlice")
        private_key = get_private_key("TestAlice")
        self.assertIsNotNone(public_key)
        self.assertIsNotNone(private_key)

    def test_missing_wallet(self):
        with self.assertRaises(ValueError):
            load_wallet("UnknownWallet")


if __name__ == "__main__":
    unittest.main()
