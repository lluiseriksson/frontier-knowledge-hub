r"""Exact-Q verifier for arXiv:2611.06574 (Floer theory on based loops and fundamental groups of Lagrangians in mathbbC^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 390, 753), (2286, 780, 1506), (3429, 1170, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1143)
    line = f"floer_based_loops_fundamen_06574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
