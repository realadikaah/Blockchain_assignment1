
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath("src"))

from sha256 import sha256
from merkle_tree import (
    get_merkle_root,
    get_merkle_proof,
    verify_merkle_proof
)
from block import create_block, calculate_block_hash


class BlockchainTests(unittest.TestCase):

    def test_sha256(self):
        self.assertEqual(
            sha256("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        )

    def test_merkle_root(self):
        records = ["Alice", "Bob", "Carol"]
        root = get_merkle_root(records)

        self.assertEqual(len(root), 64)

    def test_merkle_proof(self):
        records = ["Alice", "Bob", "Carol"]

        root = get_merkle_root(records)
        proof = get_merkle_proof(records, 0)

        result = verify_merkle_proof(
            records[0],
            proof,
            root,
            0
        )

        self.assertTrue(result)

    def test_wrong_merkle_proof(self):
        records = ["Alice", "Bob", "Carol"]

        root = get_merkle_root(records)
        proof = get_merkle_proof(records, 0)

        result = verify_merkle_proof(
            "Wrong transaction",
            proof,
            root,
            0
        )

        self.assertFalse(result)

    def test_block_hash(self):
        records = ["Alice -> Bob: 30"]

        block = create_block(
            1,
            "0" * 64,
            records,
            "Miner1"
        )

        self.assertEqual(
            block["block_hash"],
            calculate_block_hash(block)
        )


if __name__ == "__main__":
    unittest.main()
