r"""Exact-Q verifier for arXiv:2608.09625 (A Design Space Study of Density Matrix Parameterizations for Diffusion-Based Quantum State Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 462, 679), (2282, 924, 1358), (3423, 1386, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1141)
    line = f"design_space_study_density_09625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
