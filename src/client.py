
import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from wallet import create_wallet, load_wallet
from utxo import create_faucet, get_balance, create_transaction, apply_transaction
from pos import ProofOfStake
from sha256 import sha256


utxos = {}
transactions = []
accounts = {}
blocks = []

pos = ProofOfStake()


def create_account():
    name = input("Enter account name: ")

    try:
        wallet = create_wallet(name)
        accounts[name] = wallet

        create_faucet(utxos, name, 100)

        print("Account created successfully!")
        print("Initial balance: 100")

    except ValueError as error:
        print(error)


def show_balance():
    name = input("Enter account name: ")

    print("Balance:", get_balance(utxos, name))
    print("Staked:", pos.locked.get(name, 0))


def send_coins():
    sender = input("Sender: ")
    recipient = input("Recipient: ")
    amount = int(input("Amount: "))

    try:
        wallet = load_wallet(sender)

        private_key = (
            wallet["private_key"]["d"],
            wallet["private_key"]["n"]
        )

        public_key = (
            wallet["public_key"]["e"],
            wallet["public_key"]["n"]
        )

        transaction = create_transaction(
            sender, recipient, amount, utxos, private_key
        )

        from utxo import verify_transaction

        if verify_transaction(transaction, utxos, public_key):
            tx_id = apply_transaction(transaction, utxos)
            transactions.append(transaction)

            print("Transaction successful!")
            print("Transaction ID:", tx_id)
        else:
            print("Invalid transaction")

    except (ValueError, KeyError) as error:
        print(error)


def stake_coins():
    name = input("Account: ")
    amount = int(input("Amount to stake: "))

    if get_balance(utxos, name) < amount:
        print("Not enough balance")
        return

    pos.stake(name, amount)

    print("Staking successful!")


def unstake_coins():
    name = input("Account: ")
    amount = int(input("Amount to unstake: "))

    try:
        pos.unstake(name, amount)
        print("Unstaking successful!")
    except ValueError as error:
        print(error)


def create_block():
    if pos.total_stake() == 0:
        print("No active validators")
        return

    previous_hash = blocks[-1]["hash"] if blocks else "genesis"

    block_number = len(blocks) + 1

    validator = pos.select_validator(previous_hash, block_number)

    block = {
        "number": block_number,
        "validator": validator,
        "transactions": len(transactions),
        "previous_hash": previous_hash
    }

    block["hash"] = sha256(str(block))

    pos.create_block(validator)

    blocks.append(block)

    print("Block created!")
    print("Validator:", validator)
    print("Reward:", pos.rewards)
    print("Block hash:", block["hash"])


def show_blocks():
    if not blocks:
        print("No blocks yet")
        return

    for block in blocks:
        print(block)


def verify_chain():
    valid = True

    previous_hash = "genesis"

    for block in blocks:
        if block["previous_hash"] != previous_hash:
            valid = False
            break

        calculated_hash = sha256(
            str({
                "number": block["number"],
                "validator": block["validator"],
                "transactions": block["transactions"],
                "previous_hash": block["previous_hash"]
            })
        )

        if calculated_hash != block["hash"]:
            valid = False
            break

        previous_hash = block["hash"]

    print("Blockchain valid:", valid)


def main():
    while True:
        print("\n===== BLOCKCHAIN EXPLORER =====")
        print("1. Create account")
        print("2. Show balance")
        print("3. Send coins")
        print("4. Stake coins")
        print("5. Unstake coins")
        print("6. Create block")
        print("7. Show blocks")
        print("8. Verify blockchain")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            show_balance()
        elif choice == "3":
            send_coins()
        elif choice == "4":
            stake_coins()
        elif choice == "5":
            unstake_coins()
        elif choice == "6":
            create_block()
        elif choice == "7":
            show_blocks()
        elif choice == "8":
            verify_chain()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
