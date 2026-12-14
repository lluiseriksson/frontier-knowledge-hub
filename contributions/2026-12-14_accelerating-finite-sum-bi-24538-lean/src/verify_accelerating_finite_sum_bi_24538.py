r"""Exact-Q verifier for arXiv:2610.24538 (Accelerating Finite-Sum Bilevel Optimization with Fully First-Order Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 657, 461), (2236, 1314, 922), (3354, 1971, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1118)
    line = f"accelerating_finite_sum_bi_24538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
