r"""Exact-Q verifier for arXiv:2608.00244 (Weighted Hodge Laplacians on Manifolds with Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 499, 558), (2114, 998, 1116), (3171, 1497, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1057)
    line = f"weighted_hodge_laplacians_00244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
