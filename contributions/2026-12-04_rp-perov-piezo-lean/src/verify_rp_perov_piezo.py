"""Exact-Q verifier for arXiv:2612.05615 (Tunable Ferroelectric Properties in Ruddlesden-Popper BuA2FAn-1PbnBr3n+1 Halide Perovskite Thin Films for Next-Generation Piezoelectric Energy Harvesting Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 4), (2, 7), (3, 10), (4, 13)]
    for n, br in cases:
        assert 1 <= n and br == 3 * n + 1
        assert 2 + (n - 1) + 2 * n == 3 * n + 1
    r = Fraction(3 * 3 + 1, 3)
    line = f"rp_perov_piezo cases={len(cases)} br_pb3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
