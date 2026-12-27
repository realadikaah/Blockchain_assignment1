
from utxo import verify_transaction


def verify_utxo_transaction(transaction, utxos, public_key):
    return verify_transaction(transaction, utxos, public_key)


def verify_no_double_spending(transactions, utxos):
    used_inputs = set()

    for transaction in transactions:
        for tx_input in transaction["inputs"]:
            tx_id = tx_input["tx_id"]

            if tx_id in used_inputs:
                return False

            if tx_id not in utxos:
                return False

            used_inputs.add(tx_id)

    return True


def verify_balances(utxos):
    for output in utxos.values():
        if output["amount"] <= 0:
            return False

    return True


def verify_validator(validator, locked_stakes):
    return locked_stakes.get(validator, 0) > 0


def verify_block(block, previous_hash):
    if block["previous_hash"] != previous_hash:
        return False

    return True


def full_verification(transactions, utxos, public_key,
                      validator, locked_stakes):

    for transaction in transactions:
        if not verify_utxo_transaction(
            transaction, utxos, public_key
        ):
            return False

    if not verify_no_double_spending(transactions, utxos):
        return False

    if not verify_balances(utxos):
        return False

    if not verify_validator(validator, locked_stakes):
        return False

    return True
