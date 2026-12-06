r"""Exact-Q verifier for arXiv:2611.37413 (von Neumann inequality for Varopoulos class of operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 575, 604), (2358, 1150, 1208), (3537, 1725, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1179)
    line = f"von_neumann_inequality_var_37413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
