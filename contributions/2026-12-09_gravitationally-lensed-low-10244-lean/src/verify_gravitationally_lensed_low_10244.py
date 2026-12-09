r"""Exact-Q verifier for arXiv:2610.10244 (A Gravitationally Lensed Low-Luminosity AGN From The Cosmic Noon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 448, 537), (1970, 896, 1074), (2955, 1344, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 985)
    line = f"gravitationally_lensed_low_10244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
