
from sha256 import sha256


def hash_record(record):
    return sha256(record)


def build_merkle_tree(records):
    if len(records) == 0:
        return []

    level = []

    for record in records:
        level.append(hash_record(record))

    tree = [level]

    while len(level) > 1:
        new_level = []

        for i in range(0, len(level), 2):
            left = level[i]

            if i + 1 < len(level):
                right = level[i + 1]
            else:
                right = left

            new_hash = sha256(left + right)
            new_level.append(new_hash)

        level = new_level
        tree.append(level)

    return tree


def get_merkle_root(records):
    tree = build_merkle_tree(records)

    if len(tree) == 0:
        return ""

    return tree[-1][0]


def get_merkle_proof(records, record_index):
    tree = build_merkle_tree(records)

    if len(tree) == 0:
        return []

    proof = []
    index = record_index

    for level in tree[:-1]:
        if index % 2 == 0:
            sibling_index = index + 1
        else:
            sibling_index = index - 1

        if sibling_index >= len(level):
            sibling_index = index

        proof.append(level[sibling_index])
        index = index // 2

    return proof


def verify_merkle_proof(record, proof, root, record_index):
    current_hash = hash_record(record)
    index = record_index

    for sibling in proof:
        if index % 2 == 0:
            current_hash = sha256(current_hash + sibling)
        else:
            current_hash = sha256(sibling + current_hash)

        index = index // 2

    return current_hash == root


if __name__ == "__main__":
    records = [
        "Alice -> Bob: 30",
        "Bob -> Carol: 20",
        "Carol -> Alice: 10"
    ]

    root = get_merkle_root(records)

    print("Merkle Root:", root)

    proof = get_merkle_proof(records, 0)

    print("Merkle Proof:", proof)

    result = verify_merkle_proof(records[0], proof, root, 0)

    print("Proof valid:", result)