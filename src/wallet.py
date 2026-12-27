
import json
import os
from rsa import generate_keys

WALLET_FOLDER = "wallets"


def create_wallet(name):
    os.makedirs(WALLET_FOLDER, exist_ok=True)

    public_key, private_key = generate_keys(512)

    wallet = {
        "name": name,
        "public_key": {
            "e": public_key[0],
            "n": public_key[1]
        },
        "private_key": {
            "d": private_key[0],
            "n": private_key[1]
        }
    }

    filename = name.lower() + ".json"
    path = os.path.join(WALLET_FOLDER, filename)

    if os.path.exists(path):
        raise ValueError("Wallet already exists")

    with open(path, "w") as file:
        json.dump(wallet, file, indent=4)

    return wallet


def load_wallet(name):
    filename = name.lower() + ".json"
    path = os.path.join(WALLET_FOLDER, filename)

    if not os.path.exists(path):
        raise ValueError("Wallet not found")

    with open(path, "r") as file:
        wallet = json.load(file)

    return wallet


def get_public_key(name):
    wallet = load_wallet(name)

    return (
        wallet["public_key"]["e"],
        wallet["public_key"]["n"]
    )


def get_private_key(name):
    wallet = load_wallet(name)

    return (
        wallet["private_key"]["d"],
        wallet["private_key"]["n"]
    )


if __name__ == "__main__":
    wallet = create_wallet("Alice")

    print("Wallet created:", wallet["name"])
    print("Public key:", get_public_key("Alice"))
