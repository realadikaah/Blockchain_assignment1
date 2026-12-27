
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from pos import ProofOfStake


class ProofOfStakeTests(unittest.TestCase):

    def setUp(self):
        self.pos = ProofOfStake()

    def test_stake(self):
        self.pos.stake("Alice", 50)

        self.assertEqual(self.pos.locked["Alice"], 50)

    def test_unstake(self):
        self.pos.stake("Alice", 50)
        self.pos.unstake("Alice", 20)

        self.assertEqual(self.pos.locked["Alice"], 30)

    def test_validator_selection(self):
        self.pos.stake("Alice", 50)
        self.pos.stake("Bob", 30)

        validator = self.pos.select_validator("genesis_hash", 1)

        self.assertIn(validator, ["Alice", "Bob"])

    def test_block_reward(self):
        self.pos.stake("Alice", 50)

        block = self.pos.create_block("Alice")

        self.assertEqual(block["reward"], 10)
        self.assertEqual(self.pos.stakes["Alice"], 60)

    def test_invalid_stake(self):
        with self.assertRaises(ValueError):
            self.pos.stake("Alice", -10)

    def test_invalid_unstake(self):
        with self.assertRaises(ValueError):
            self.pos.unstake("Alice", 10)


if __name__ == "__main__":
    unittest.main()
