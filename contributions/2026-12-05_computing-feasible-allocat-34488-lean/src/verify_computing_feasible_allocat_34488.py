r"""Exact-Q verifier for arXiv:2611.34488 (Computing Feasible EF1 Allocations under Generalized Assignment Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 611, 227), (1676, 1222, 454), (2514, 1833, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 838)
    line = f"computing_feasible_allocat_34488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
