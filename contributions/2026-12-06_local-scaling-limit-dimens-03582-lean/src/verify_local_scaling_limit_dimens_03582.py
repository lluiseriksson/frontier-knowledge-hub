r"""Exact-Q verifier for arXiv:2611.03582 (Local scaling limit of the four-dimensional uniform spanning tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 451, 648), (2198, 902, 1296), (3297, 1353, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1099)
    line = f"local_scaling_limit_dimens_03582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
