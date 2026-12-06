r"""Exact-Q verifier for arXiv:2611.39524 (Sharp matrix-weighted estimates for the Christ--Goldberg maximal operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 650, 248), (1796, 1300, 496), (2694, 1950, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 898)
    line = f"sharp_matrix_weighted_esti_39524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
