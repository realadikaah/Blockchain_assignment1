
import json
import secrets

from sha256 import sha256
from signature import sign, verify


def create_faucet(utxos, account, amount=100):
    tx_id = sha256(account + str(secrets.randbits(128)))

    utxos[tx_id + ":0"] = {
        "owner": account,
        "amount": amount
    }

    return tx_id


def get_balance(utxos, account):
    balance = 0

    for output in utxos.values():
        if output["owner"] == account:
            balance += output["amount"]

    return balance


def transaction_message(tx_input, outputs):
    data = {
        "input": tx_input,
        "outputs": outputs
    }

    return json.dumps(data, sort_keys=True)


def create_transaction(sender, recipient, amount, utxos, private_key):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    selected = []
    total = 0

    for tx_id, output in utxos.items():
        if output["owner"] == sender:
            selected.append({
                "tx_id": tx_id,
                "owner": sender,
                "amount": output["amount"]
            })

            total += output["amount"]

            if total >= amount:
                break

    if total < amount:
        raise ValueError("Not enough balance")

    outputs = [
        {
            "owner": recipient,
            "amount": amount
        }
    ]

    if total > amount:
        outputs.append({
            "owner": sender,
            "amount": total - amount
        })

    inputs = []

    for tx_input in selected:
        message = transaction_message(tx_input, outputs)

        inputs.append({
            "tx_id": tx_input["tx_id"],
            "signature": sign(message, private_key)
        })

    return {
        "inputs": inputs,
        "outputs": outputs
    }


def verify_transaction(transaction, utxos, public_key):
    total_input = 0

    outputs = transaction["outputs"]

    for tx_input in transaction["inputs"]:
        tx_id = tx_input["tx_id"]

        if tx_id not in utxos:
            return False

        previous_output = utxos[tx_id]

        message_input = {
            "tx_id": tx_id,
            "owner": previous_output["owner"],
            "amount": previous_output["amount"]
        }

        message = transaction_message(message_input, outputs)

        if not verify(message, tx_input["signature"], public_key):
            return False

        total_input += previous_output["amount"]

    total_output = sum(output["amount"] for output in outputs)

    return total_input >= total_output


def apply_transaction(transaction, utxos):
    for tx_input in transaction["inputs"]:
        del utxos[tx_input["tx_id"]]

    transaction_data = json.dumps(transaction, sort_keys=True)
    tx_id = sha256(transaction_data)

    for index, output in enumerate(transaction["outputs"]):
        utxos[tx_id + ":" + str(index)] = {
            "owner": output["owner"],
            "amount": output["amount"]
        }

    return tx_id
