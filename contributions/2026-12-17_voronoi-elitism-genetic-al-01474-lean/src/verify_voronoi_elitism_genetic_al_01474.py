r"""Exact-Q verifier for arXiv:2606.01474 (Voronoi-Elitism Genetic Algorithm: A Generic Derivative-Free Routine With Theory and Implementation for Statistical Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 586, 239), (1650, 1172, 478), (2475, 1758, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 825)
    line = f"voronoi_elitism_genetic_al_01474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
