
from sha256 import sha256


class ProofOfStake:

    def __init__(self):
        self.stakes = {}
        self.locked = {}
        self.rewards = 10

    def stake(self, account, amount):
        if amount <= 0:
            raise ValueError("Stake must be positive")

        balance = self.stakes.get(account, 0)

        self.stakes[account] = balance + amount
        self.locked[account] = self.locked.get(account, 0) + amount

    def unstake(self, account, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        current = self.locked.get(account, 0)

        if amount > current:
            raise ValueError("Not enough staked coins")

        self.locked[account] = current - amount
        self.stakes[account] -= amount

    def total_stake(self):
        return sum(self.locked.values())

    def select_validator(self, previous_hash, block_number):
        total = self.total_stake()

        if total == 0:
            raise ValueError("No active validators")

        seed = sha256(previous_hash + str(block_number))
        ticket = int(seed, 16) % total

        current = 0

        for account, amount in self.locked.items():
            current += amount

            if ticket < current:
                return account

    def create_block(self, validator):
        if self.locked.get(validator, 0) <= 0:
            raise ValueError("Account is not a validator")

        self.stakes[validator] += self.rewards

        return {
            "validator": validator,
            "reward": self.rewards
        }


if __name__ == "__main__":
    pos = ProofOfStake()

    pos.stake("Alice", 50)
    pos.stake("Bob", 30)

    validator = pos.select_validator("genesis_hash", 1)

    print("Selected validator:", validator)

    block = pos.create_block(validator)

    print("Block:", block)
    print("Total stake:", pos.total_stake())
    print("Validator balance:", pos.stakes[validator])
