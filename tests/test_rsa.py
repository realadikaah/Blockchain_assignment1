
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from rsa import (
    gcd,
    modular_power,
    modular_inverse,
    is_prime,
    generate_keys,
    encrypt,
    decrypt
)


class RSATests(unittest.TestCase):

    def test_gcd(self):
        self.assertEqual(gcd(48, 18), 6)

    def test_modular_power(self):
        self.assertEqual(modular_power(2, 10, 1000), 24)

    def test_modular_inverse(self):
        self.assertEqual(modular_inverse(17, 3120), 2753)

    def test_prime(self):
        self.assertTrue(is_prime(61))
        self.assertFalse(is_prime(100))

    def test_example_encryption(self):
        public_key = (17, 3233)
        private_key = (2753, 3233)

        encrypted = encrypt(65, public_key)
        decrypted = decrypt(encrypted, private_key)

        self.assertEqual(encrypted, 2790)
        self.assertEqual(decrypted, 65)

    def test_generated_keys(self):
        public_key, private_key = generate_keys(512)

        message = 12345

        encrypted = encrypt(message, public_key)
        decrypted = decrypt(encrypted, private_key)

        self.assertEqual(decrypted, message)


if __name__ == "__main__":
    unittest.main()
