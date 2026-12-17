
def create_transaction(sender, receiver, amount):
    return sender + " -> " + receiver + ": " + str(amount)


def create_reward(miner_name):
    return "reward -> " + miner_name + ": 50"
