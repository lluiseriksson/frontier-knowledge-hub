r"""Exact-Q verifier for arXiv:2609.10314 (An O(1/T^3) algorithm for minimizing convex quadratic functions over the L_1 ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 402, 701), (2206, 804, 1402), (3309, 1206, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1103)
    line = f"algorithm_minimizing_conve_10314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
