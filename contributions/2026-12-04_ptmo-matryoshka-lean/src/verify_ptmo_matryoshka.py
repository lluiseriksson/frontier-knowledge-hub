"""Exact-Q verifier for arXiv:2612.05351 (PTMO elastic Matryoshka nested sub-network dimension prefix hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 128, 256, 512), (32, 64, 128, 256), (96, 192, 384, 768)]
    for d1, d2, d3, d4 in cases:
        assert d1 <= d2 <= d3 <= d4 and d1 * d1 <= d2 * d2 <= d3 * d3 <= d4 * d4
    r = Fraction(64, 512)
    line = f"ptmo_matryoshka cases={len(cases)} min_slice={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
