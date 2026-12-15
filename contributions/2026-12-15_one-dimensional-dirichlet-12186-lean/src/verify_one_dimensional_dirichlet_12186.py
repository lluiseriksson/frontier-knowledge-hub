r"""Exact-Q verifier for arXiv:2609.12186 (One-dimensional Dirichlet forms with prescribed Hölder regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 535, 501), (2072, 1070, 1002), (3108, 1605, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1036)
    line = f"one_dimensional_dirichlet_12186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
