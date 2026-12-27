
# Blockchain Assignment 2

## About the Project

This project is a Python-based blockchain application developed as a continuation of Assignment 1.

The assignment focuses on asymmetric encryption, digital signatures, accounts and wallets, UTXO transactions, Proof of Stake and blockchain verification.

## Technologies Used

- Python 3
- RSA encryption
- SHA-256 hashing
- Digital signatures
- UTXO model
- Proof of Stake
- Unit testing

## Project Structure

```text
Blockchain_assignment1/
├── src/
│   ├── rsa.py
│   ├── signature.py
│   ├── wallet.py
│   ├── utxo.py
│   ├── pos.py
│   ├── verification.py
│   ├── client.py
│   ├── sha256.py
│   ├── merkle_tree.py
│   ├── transaction.py
│   ├── block.py
│   ├── blockchain.py
│   ├── miner.py
│   └── main.py
├── tests/
├── wallets/
├── data/
├── report/
├── chain.json
├── README.md
└── PROMPTS.md
```

## Main Features

1. RSA key generation, encryption and decryption.
2. Digital signatures and signature verification.
3. Account and wallet creation.
4. UTXO-based transactions.
5. Faucet transactions.
6. Proof of Stake validator selection.
7. Staking and unstaking.
8. Basic blockchain verification.
9. Console client and blockchain explorer.
10. Unit tests for the main modules.

## Installation

Make sure Python 3 is installed.

Clone the repository and open the project folder:

```bash
git clone -b assignment-2 https://github.com/realadikaah/Blockchain_assignment1.git
cd Blockchain_assignment1
```

No external Python packages are required for the current implementation.

## How to Run

Run the console application:

```bash
python3 src/client.py
```

Run the RSA example:

```bash
python3 src/rsa.py
```

Run the Proof of Stake example:

```bash
python3 src/pos.py
```

Run all unit tests:

```bash
python3 -m unittest discover -s tests -v
```

## Testing

The project includes unit tests for:

- RSA operations
- Digital signatures
- Wallet creation
- UTXO transactions
- Proof of Stake
- Blockchain verification
- SHA-256 and Merkle Tree functionality

## Conclusion

This assignment demonstrates the main concepts of blockchain security and transaction processing. It extends the first assignment with RSA encryption, digital signatures, wallet management, UTXO transactions and Proof of Stake.
