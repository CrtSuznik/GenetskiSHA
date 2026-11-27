import json
import os
from sha256_hasher import compute_sha256

OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "shaKeyValuePairs.json")
START_NUM = 0
END_NUM = 100000


def generate_sha_json():
    print(f"Generating SHA-256 key-value pairs for numbers {START_NUM} to {END_NUM}...")
    data = {}
    for num in range(START_NUM, END_NUM + 1):
        key = str(num)
        hex_hash, _ = compute_sha256(key)
        data[key] = hex_hash

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Done! Saved {len(data):,} entries to {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_sha_json()
