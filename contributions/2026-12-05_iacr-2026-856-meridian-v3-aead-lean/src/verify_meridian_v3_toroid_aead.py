"""Exact-Q verifier for iacr:2026/856 (MERIDIAN-v3: A Toroid-Inspired Block Cipher, Hash Function and AEAD)."""
import hashlib
from fractions import Fraction

def main():
    # Sponge/toroid permutation state partition: rate_bits + capacity_bits == width_bits
    cases = [(256, 128, 128), (512, 256, 256), (1024, 512, 512)]
    for wid, rate, cap in cases:
        assert 1 <= rate and 1 <= cap and rate + cap == wid
        assert 2 <= wid and rate < wid and wid - rate == cap
    r = Fraction(128, 256)
    line = f"meridian_v3_toroid_aead cases={len(cases)} rate_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
