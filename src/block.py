
from datetime import datetime
from sha256 import sha256
from merkle_tree import get_merkle_root
from transaction import create_transaction


def create_block(block_number, previous_hash, records, miner_name, nonce=0):
    timestamp = datetime.now().isoformat()

    merkle_root = get_merkle_root(records)

    block = {
        "block_number": block_number,
        "timestamp": timestamp,
        "previous_hash": previous_hash,
        "merkle_root": merkle_root,
        "miner_name": miner_name,
        "nonce": nonce,
        "records": records
    }

    block["block_hash"] = calculate_block_hash(block)

    return block


def calculate_block_hash(block):
    header = (
        str(block["block_number"]) +
        block["timestamp"] +
        block["previous_hash"] +
        block["merkle_root"] +
        block["miner_name"] +
        str(block["nonce"])
    )

    return sha256(header)


def show_block(block):
    print("\nBlock:", block["block_number"])
    print("Time:", block["timestamp"])
    print("Miner:", block["miner_name"])
    print("Previous hash:", block["previous_hash"])
    print("Merkle root:", block["merkle_root"])
    print("Nonce:", block["nonce"])
    print("Block hash:", block["block_hash"])
    print("Records:")

    for record in block["records"]:
        print("-", record)