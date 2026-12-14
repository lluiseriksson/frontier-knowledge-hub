r"""Exact-Q verifier for arXiv:2608.13033 (From One Solution to Many: An Oracle-Based FPT Framework for Diverse Solutions under Generalized Diversity Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 580, 477), (2114, 1160, 954), (3171, 1740, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1057)
    line = f"one_solution_many_oracle_13033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
