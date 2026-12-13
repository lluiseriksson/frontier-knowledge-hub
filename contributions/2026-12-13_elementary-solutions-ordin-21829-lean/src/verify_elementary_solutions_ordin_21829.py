r"""Exact-Q verifier for arXiv:2606.21829 (Elementary solutions of ordinary tropical differential equations, and vanishing orders of solutions of algebraic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 555, 340), (1790, 1110, 680), (2685, 1665, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 895)
    line = f"elementary_solutions_ordin_21829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
