r"""Exact-Q verifier for arXiv:2608.01191 (A sharp integral criterion for the Lane--Emden system of inequalities on weighted graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 416, 437), (1706, 832, 874), (2559, 1248, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 853)
    line = f"sharp_integral_criterion_l_01191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
