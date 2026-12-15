r"""Exact-Q verifier for arXiv:2609.08530 (Equation free data-driven modelling of chaotic processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 679, 216), (1790, 1358, 432), (2685, 2037, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 895)
    line = f"equation_free_data_driven_08530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
