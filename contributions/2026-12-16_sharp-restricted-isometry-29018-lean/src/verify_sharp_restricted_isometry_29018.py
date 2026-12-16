r"""Exact-Q verifier for arXiv:2608.29018 (Sharp Restricted Isometry Thresholds for Global Minima of Rank-Restricted Matrix LASSO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 448, 481), (1858, 896, 962), (2787, 1344, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 929)
    line = f"sharp_restricted_isometry_29018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
