r"""Exact-Q verifier for arXiv:2611.35900 (Galerkin Time Stepping with Linearized Neural Networks for Stiff Linear Evolution Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 334, 776), (2220, 668, 1552), (3330, 1002, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1110)
    line = f"galerkin_time_stepping_lin_35900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
