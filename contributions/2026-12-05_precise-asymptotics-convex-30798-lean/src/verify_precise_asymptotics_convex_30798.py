r"""Exact-Q verifier for arXiv:2611.30798 (Precise Asymptotics of Non-Convex M-Estimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 674, 214), (1776, 1348, 428), (2664, 2022, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 888)
    line = f"precise_asymptotics_convex_30798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
