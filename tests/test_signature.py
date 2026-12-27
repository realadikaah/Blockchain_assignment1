
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from rsa import generate_keys
from signature import sign, verify


class SignatureTests(unittest.TestCase):

    def setUp(self):
        self.public_key, self.private_key = generate_keys(512)
        self.message = "Alice sends 10 coins to Bob"

    def test_valid_signature(self):
        signature = sign(self.message, self.private_key)

        self.assertTrue(
            verify(self.message, signature, self.public_key)
        )

    def test_modified_message(self):
        signature = sign(self.message, self.private_key)

        self.assertFalse(
            verify("Alice sends 100 coins to Bob",
                   signature, self.public_key)
        )

    def test_wrong_signature(self):
        signature = sign(self.message, self.private_key)

        self.assertFalse(
            verify(self.message, signature + 1, self.public_key)
        )


if __name__ == "__main__":
    unittest.main()
