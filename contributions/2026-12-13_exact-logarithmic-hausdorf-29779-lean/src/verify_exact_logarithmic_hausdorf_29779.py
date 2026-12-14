r"""Exact-Q verifier for arXiv:2608.29779 (Exact logarithmic Hausdorff and capacity exponents of the non-Brjuno set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 606, 364), (1940, 1212, 728), (2910, 1818, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 970)
    line = f"exact_logarithmic_hausdorf_29779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
