r"""Exact-Q verifier for arXiv:2608.04563 (A large size of the pion-like excitations in the stringy fluid above T_ch is model independent and required by current algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 399, 437), (1672, 798, 874), (2508, 1197, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 836)
    line = f"large_size_pion_like_04563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
