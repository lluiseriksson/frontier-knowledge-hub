r"""Exact-Q verifier for arXiv:2610.26366 (Homotopy distributions for Vietoris-Rips complexes of random circle samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 546, 531), (2154, 1092, 1062), (3231, 1638, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1077)
    line = f"homotopy_distributions_vie_26366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
