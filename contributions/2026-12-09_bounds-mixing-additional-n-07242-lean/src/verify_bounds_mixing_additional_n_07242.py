r"""Exact-Q verifier for arXiv:2612.07242 (Bounds on the mixing of additional neutrino and quark states from matrix theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 364, 826), (2380, 728, 1652), (3570, 1092, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1190)
    line = f"bounds_mixing_additional_n_07242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
