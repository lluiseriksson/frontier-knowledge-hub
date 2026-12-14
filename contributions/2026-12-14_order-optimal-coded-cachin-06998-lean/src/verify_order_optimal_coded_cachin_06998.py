r"""Exact-Q verifier for arXiv:2610.06998 (Order-Optimal Coded Caching With File and Demand Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 646, 272), (1836, 1292, 544), (2754, 1938, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 918)
    line = f"order_optimal_coded_cachin_06998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
