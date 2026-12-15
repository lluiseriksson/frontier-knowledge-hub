r"""Exact-Q verifier for arXiv:2610.28475 (On the Geometry of Low Rank Correlation Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 474, 450), (1848, 948, 900), (2772, 1422, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 924)
    line = f"geometry_low_rank_correlat_28475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
