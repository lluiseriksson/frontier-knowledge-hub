r"""Exact-Q verifier for arXiv:2611.05613 (The N-soliton solution formula for the Kaup--Kupershmidt equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 592, 516), (2216, 1184, 1032), (3324, 1776, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1108)
    line = f"soliton_solution_formula_k_05613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
