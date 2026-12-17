
from blockchain import (
    create_genesis_block,
    add_record,
    get_pending_records,
    get_blocks,
    verify_blockchain
)

from transaction import create_transaction
from miner import mine_block
from block import show_block
from merkle_tree import get_merkle_proof, verify_merkle_proof


def menu():
    print("\nBLOCKCHAIN")
    print("1. Add transaction")
    print("2. Show pending transactions")
    print("3. Mine block")
    print("4. Verify blockchain")
    print("5. Show all blocks")
    print("6. Show block details")
    print("7. Check transaction with Merkle Proof")
    print("0. Exit")


def main():
    create_genesis_block()

    while True:
        menu()

        choice = input("Choose option: ")

        if choice == "1":
            sender = input("Sender: ")
            receiver = input("Receiver: ")
            amount = input("Amount: ")

            record = create_transaction(sender, receiver, amount)
            add_record(record)

            print("Transaction added!")

        elif choice == "2":
            records = get_pending_records()

            if len(records) == 0:
                print("No pending transactions")
            else:
                for record in records:
                    print("-", record)

        elif choice == "3":
            miner_name = input("Miner name: ")
            mine_block(miner_name)

        elif choice == "4":
            result, message = verify_blockchain()
            print(message)

        elif choice == "5":
            blocks = get_blocks()

            for block in blocks:
                print(
                    "Block:",
                    block["block_number"],
                    "| Hash:",
                    block["block_hash"]
                )

        elif choice == "6":
            blocks = get_blocks()

            number = int(input("Enter block number: "))

            if 0 <= number < len(blocks):
                show_block(blocks[number])
            else:
                print("Block not found")

        elif choice == "7":
            blocks = get_blocks()

            number = int(input("Enter block number: "))

            if number < 0 or number >= len(blocks):
                print("Block not found")
                continue

            records = blocks[number]["records"]

            for i in range(len(records)):
                print(i, "-", records[i])

            index = int(input("Enter transaction number: "))

            if index < 0 or index >= len(records):
                print("Transaction not found")
                continue

            proof = get_merkle_proof(records, index)

            result = verify_merkle_proof(
                records[index],
                proof,
                blocks[number]["merkle_root"],
                index
            )

            print("Merkle Proof:", proof)
            print("Proof valid:", result)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
