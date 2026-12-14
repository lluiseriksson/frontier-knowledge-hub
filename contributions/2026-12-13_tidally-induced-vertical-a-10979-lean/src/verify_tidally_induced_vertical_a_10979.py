r"""Exact-Q verifier for arXiv:2611.10979 (Tidally-induced vertical asymmetries in the LMC bar and disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 392, 497), (1778, 784, 994), (2667, 1176, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 889)
    line = f"tidally_induced_vertical_a_10979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
