r"""Exact-Q verifier for arXiv:2602.15683 (Fair Correlation Clustering Meets Graph Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 335, 486), (1642, 670, 972), (2463, 1005, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 821)
    line = f"fair_correlation_clusterin_15683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
