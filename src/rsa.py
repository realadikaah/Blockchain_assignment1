
import secrets
import math


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def modular_power(base, exponent, modulus):
    result = 1
    base = base % modulus

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus

        exponent = exponent // 2
        base = (base * base) % modulus

    return result


def modular_inverse(e, phi):
    old_r, r = e, phi
    old_s, s = 1, 0

    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s

    if old_r != 1:
        raise ValueError("Modular inverse does not exist")

    return old_s % phi


def is_prime(n, rounds=40):
    if n < 2:
        return False

    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    for prime in small_primes:
        if n == prime:
            return True
        if n % prime == 0:
            return False

    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = modular_power(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = (x * x) % n

            if x == n - 1:
                break
        else:
            return False

    return True


def generate_prime(bits):
    while True:
        number = secrets.randbits(bits)
        number |= (1 << (bits - 1)) | 1

        if is_prime(number):
            return number


def generate_keys(bits=512):
    if bits < 512 or bits % 2 != 0:
        raise ValueError("Key size must be even and at least 512 bits")

    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)

    while p == q:
        q = generate_prime(bits // 2)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537

    while gcd(e, phi) != 1:
        e += 2

    d = modular_inverse(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


def encrypt(message, public_key):
    e, n = public_key

    if not isinstance(message, int) or message < 0 or message >= n:
        raise ValueError("Message must be an integer between 0 and n-1")

    return modular_power(message, e, n)


def decrypt(ciphertext, private_key):
    d, n = private_key

    if not isinstance(ciphertext, int) or ciphertext < 0 or ciphertext >= n:
        raise ValueError("Invalid ciphertext")

    return modular_power(ciphertext, d, n)


if __name__ == "__main__":
    print("RSA Encryption Test")

    public_key, private_key = generate_keys(512)

    message = 65

    encrypted = encrypt(message, public_key)
    decrypted = decrypt(encrypted, private_key)

    print("Original message:", message)
    print("Encrypted message:", encrypted)
    print("Decrypted message:", decrypted)
    print("Keys generated successfully:", decrypted == message)

    print("\nAssignment Example")

    p = 61
    q = 53
    n = p * q
    e = 17
    d = 2753

    example_public = (e, n)
    example_private = (d, n)

    encrypted = encrypt(65, example_public)
    decrypted = decrypt(encrypted, example_private)

    print("p:", p)
    print("q:", q)
    print("n:", n)
    print("e:", e)
    print("d:", d)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
