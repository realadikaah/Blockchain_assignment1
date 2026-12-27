
from rsa import modular_power
from sha256 import sha256


def sign(message, private_key):
    d, n = private_key

    message_hash = int(sha256(message), 16)

    signature = modular_power(message_hash, d, n)

    return signature


def verify(message, signature, public_key):
    e, n = public_key

    if signature < 0 or signature >= n:
        return False

    message_hash = int(sha256(message), 16)

    verified_hash = modular_power(signature, e, n)

    return verified_hash == message_hash


if __name__ == "__main__":
    from rsa import generate_keys

    public_key, private_key = generate_keys(512)

    message = "Alice sends 10 coins to Bob"

    signature = sign(message, private_key)

    print("Message:", message)
    print("Signature:", signature)
    print("Valid signature:", verify(message, signature, public_key))

    changed_message = "Alice sends 100 coins to Bob"

    print("Tampered message:", changed_message)
    print("Valid after modification:",
          verify(changed_message, signature, public_key))
