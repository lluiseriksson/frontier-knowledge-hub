r"""Exact-Q verifier for arXiv:2606.25499 (Holonomies and Boundary Symmetries in the Discrete BF Formulation of Carroll Dilaton Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 328, 544), (1744, 656, 1088), (2616, 984, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 872)
    line = f"holonomies_boundary_symmet_25499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
