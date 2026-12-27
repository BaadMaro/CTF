"""Decrypt HiveBeacon's ip:port. Usage: decrypt_config.py HOSTNAME [HOSTNAME ...]
Needs: pip install cryptography"""
import sys, hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

CHECK = bytes.fromhex("1ceae79a23e3d2a2f1646c9c407186a6946bdb21882454038d853cc79aa25703")
SALT = bytes.fromhex("c41d7a2e9b6f3d08e5a1c7b2f0946d3e")
BLOB = bytes.fromhex("d812f02fdede8cc54522fc870b2d2cb81654e6b64502bdd4019b98a175705696")

for name in sys.argv[1:]:
    host = name.upper().encode()
    if hashlib.sha256(host).digest() != CHECK:
        print(f"{name}: not the target host")
        continue
    key = hashlib.sha256(host + SALT).digest()
    iv = hashlib.sha256(key).digest()[:16]
    d = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    plain = d.update(BLOB) + d.finalize()
    print(f"{name}: {plain[:-plain[-1]].decode()}")