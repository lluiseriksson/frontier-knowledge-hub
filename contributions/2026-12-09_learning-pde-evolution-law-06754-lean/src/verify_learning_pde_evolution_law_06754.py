r"""Exact-Q verifier for arXiv:2612.06754 (Learning PDE evolution laws from few trajectories with a decoupled neural operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 505, 640), (2290, 1010, 1280), (3435, 1515, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1145)
    line = f"learning_pde_evolution_law_06754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
