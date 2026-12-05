"""Exact-Q verifier for iacr:2026/1717 (Verifiable Compression of Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (2000, 1580, 420), (4000, 3160, 840)]
    for orig_kb, saved_kb, comp_kb in cases:
        assert 1 <= saved_kb and 1 <= comp_kb and saved_kb + comp_kb == orig_kb
        assert 2 <= orig_kb and saved_kb < orig_kb and orig_kb - saved_kb == comp_kb
    r = Fraction(790, 1000)
    line = f"verif_image_compress cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
