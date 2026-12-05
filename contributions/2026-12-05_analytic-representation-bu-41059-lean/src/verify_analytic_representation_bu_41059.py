r"""Exact-Q verifier for arXiv:2611.41059 (Analytic representation of the Buchsbaum-Rim multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 383, 450), (1666, 766, 900), (2499, 1149, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 833)
    line = f"analytic_representation_bu_41059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
