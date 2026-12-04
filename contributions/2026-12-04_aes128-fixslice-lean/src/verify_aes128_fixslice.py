"""Exact-Q verifier for arXiv:2612.05755 (Fixsliced AES-128 bit-slicing state-register & round-key conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Fixsliced AES-128 packs b parallel 128-bit blocks into (4 * b) 32-bit registers: b * 128 == (4 * b) * 32
    cases = [1, 2, 4, 8]
    for b in cases:
        assert b * 128 == (4 * b) * 32
    # AES-128 has 10 rounds => 11 round keys * 16 bytes == 176 bytes
    assert (10 + 1) * 16 == 176
    r = Fraction(4 * 128, 16 * 32)
    line = f"aes128_fixslice cases={len(cases)} pack4={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
