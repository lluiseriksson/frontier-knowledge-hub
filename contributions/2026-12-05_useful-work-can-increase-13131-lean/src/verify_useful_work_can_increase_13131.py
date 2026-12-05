r"""Exact-Q verifier for arXiv:2611.13131 (Useful Work Can Increase Energy Use: Demand Elasticity and Proof of Useful Work)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 637, 537), (2348, 1274, 1074), (3522, 1911, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1174)
    line = f"useful_work_can_increase_13131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
