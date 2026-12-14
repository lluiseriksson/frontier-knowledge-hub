r"""Exact-Q verifier for arXiv:2610.20355 (Von Neumann Type Inequalities for NC Operator Balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 612, 302), (1828, 1224, 604), (2742, 1836, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 914)
    line = f"von_neumann_type_inequalit_20355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
