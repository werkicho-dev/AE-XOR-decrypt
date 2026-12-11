def xor_decrypt_hex(key: int, hex_ciphertext: str) -> str:
    # Restrict the key to a single byte (0-255)
    byte_key = key & 0xFF
    # Convert the hexadecimal string into raw bytes
    cipher_bytes = bytes.fromhex(hex_ciphertext.strip())
    # XOR each ciphertext byte with the single-byte key
    plain_bytes = bytes(b ^ byte_key for b in cipher_bytes)
    # Convert the decrypted bytes into readable text
    return plain_bytes.decode("utf-8", errors="replace")


def main() -> None:
    # Prompt the user for a single-byte key and hex ciphertext
    key = int(input("Enter XOR key: ").strip())
    ciphertext_hex = input("Enter ciphertext (HEX): ").strip()

    decrypted = xor_decrypt_hex(key, ciphertext_hex)
    print(f"\nDecrypted message: {decrypted}")


if __name__ == "__main__":
    main()
