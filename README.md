# Blockchain Assignment 1

## About the Project

This project is a simple blockchain application made with Python.
The program allows users to add transactions, create blocks, mine new blocks and check if the blockchain is valid.
It also uses SHA-256 hashing and Merkle Trees to make the blockchain more secure.

## Technologies Used
Python, JSON, SHA-256, Merkle Tree, Proof of Work

## Project Structure

```text
Blockchain_assignment1/
│
├── src/
│   ├── sha256.py
│   ├── merkle_tree.py
│   ├── transaction.py
│   ├── block.py
│   ├── blockchain.py
│   ├── miner.py
│   └── main.py
│
├── chain.json
├── README.md
└── PROMPTS.md
```

## Main Features

1. SHA-256 hashing implemented from scratch.
2. Merkle Tree construction and Merkle Root calculation.
3. Merkle Proof verification for transactions.
4. Block creation with transaction records.
5. Genesis Block creation.
6. Mining blocks using Proof of Work.
7. Mining difficulty requires the block hash to start with `00`.
8. Each mined block gives the miner a reward of 50.
9. Blockchain verification.
10. Detection of changes in stored transactions.
11. Two clients can use the same `chain.json` file.

## How to Run

Make sure Python 3 is installed.

Open the project folder in the terminal and run:

```bash
python3 src/main.py
```

The main menu will appear.

## Menu Options

1. Add transaction
2. Show pending transactions
3. Mine block
4. Verify blockchain
5. Show all blocks
6. Show block details
7. Check transaction with Merkle Proof
0. Exit

## Testing

The project was tested with different inputs.

- SHA-256 was tested with empty input, `abc` and `Hello`.
- Avalanche Effect was checked by changing one letter.
- Merkle Root and Merkle Proof were tested.
- Block mining was tested with the required `00` prefix.
- Blockchain verification was tested.
- Two clients were opened to check shared blockchain data.
- Transaction modification was tested to check error detection.

## Conclusion

During this assignment, I learned how a basic blockchain works, how blocks are connected using hashes, how Merkle Trees are used and how Proof of Work mining is performed.