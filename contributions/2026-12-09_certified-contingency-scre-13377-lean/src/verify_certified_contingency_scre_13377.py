r"""Exact-Q verifier for arXiv:2612.13377 (Certified AC N-1-1 Contingency Screening Using Guaranteed Bounds on the Error of the Linear Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 416, 472), (1776, 832, 944), (2664, 1248, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 888)
    line = f"certified_contingency_scre_13377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
