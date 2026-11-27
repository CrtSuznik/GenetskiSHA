import hashlib
import sys


def compute_sha256(text: str) -> tuple[str, str]:
    """
    Takes an input string and returns its SHA-256 hash
    as both a 64-character hex string and a 256-bit binary string.
    """
    encoded = text.encode("utf-8")
    digest_bytes = hashlib.sha256(encoded).digest()
    hex_hash = digest_bytes.hex()
    bin_hash = "".join(f"{byte:08b}" for byte in digest_bytes)
    return hex_hash, bin_hash


if __name__ == "__main__":
    # Accept input from command-line arguments or interactive prompt
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        try:
            user_input = input("Enter text to hash with SHA-256: ")
        except EOFError:
            user_input = "test"

    hex_digest, bin_digest = compute_sha256(user_input)

    print(f"\nInput      : {user_input}")
    print(f"SHA-256 Hex: {hex_digest}")
    print(f"SHA-256 Bin: {bin_digest} ({len(bin_digest)} bits)")
