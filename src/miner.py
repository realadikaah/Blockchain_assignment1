
from block import create_block, calculate_block_hash
from blockchain import (
    create_genesis_block,
    get_blocks,
    get_pending_records,
    add_block
)
from transaction import create_reward


def mine_block(miner_name):
    create_genesis_block()

    blocks = get_blocks()
    pending = get_pending_records()

    if len(pending) == 0:
        print("No transactions to mine")
        return

    previous_block = blocks[-1]
    previous_hash = previous_block["block_hash"]

    records = pending.copy()
    records.append(create_reward(miner_name))

    block_number = len(blocks)

    nonce = 0

    block = create_block(
        block_number,
        previous_hash,
        records,
        miner_name,
        nonce
    )

    print("Mining started...")

    while not block["block_hash"].startswith("00"):
        nonce += 1
        block["nonce"] = nonce
        block["block_hash"] = calculate_block_hash(block)

    add_block(block)

    print("\nBlock mined successfully!")
    print("Miner:", miner_name)
    print("Nonce:", nonce)
    print("Block hash:", block["block_hash"])
    print("Reward: 50")

if __name__ == "__main__":
    mine_block("Miner1")
