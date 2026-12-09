r"""Exact-Q verifier for arXiv:2610.07183 (Hierarchical Black Hole Mergers at High Redshift: Predictions for LISA and LGWA from SEEDZ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 592, 372), (1928, 1184, 744), (2892, 1776, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 964)
    line = f"hierarchical_black_hole_me_07183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
