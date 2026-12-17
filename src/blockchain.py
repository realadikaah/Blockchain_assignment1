
import json
import os

from block import create_block, calculate_block_hash
from merkle_tree import get_merkle_root


CHAIN_FILE = "chain.json"


def save_data(data):
    with open(CHAIN_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    if not os.path.exists(CHAIN_FILE):
        data = {"blocks": [], "pending": []}
        save_data(data)
        return data

    with open(CHAIN_FILE, "r") as file:
        return json.load(file)


def create_genesis_block():
    data = load_data()

    if len(data["blocks"]) == 0:
        block = create_block(0, "0", ["Genesis Block"], "System", 0)
        data["blocks"].append(block)
        save_data(data)


def add_record(record):
    data = load_data()
    data["pending"].append(record)
    save_data(data)


def get_pending_records():
    return load_data()["pending"]


def get_blocks():
    return load_data()["blocks"]


def add_block(block):
    data = load_data()
    data["blocks"].append(block)
    data["pending"] = []
    save_data(data)


def verify_blockchain():
    blocks = get_blocks()

    if len(blocks) == 0:
        return False, "Blockchain is empty"

    for i in range(len(blocks)):
        block = blocks[i]

        if block["block_number"] != i:
            return False, "Wrong block number"

        if i > 0:
            if block["previous_hash"] != blocks[i - 1]["block_hash"]:
                return False, "Wrong previous hash"

        if get_merkle_root(block["records"]) != block["merkle_root"]:
            return False, "Wrong Merkle root"

        block_hash = calculate_block_hash(block)

        if block_hash != block["block_hash"]:
            return False, "Wrong block hash"

        if i > 0 and not block_hash.startswith("00"):
            return False, "Wrong Proof of Work"

    return True, "Blockchain is valid"
