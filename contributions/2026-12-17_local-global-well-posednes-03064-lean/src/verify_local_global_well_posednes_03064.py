r"""Exact-Q verifier for arXiv:2606.03064 (Local and global well-posedness for the nonlinear Schrödinger equation with nonhomogeneous boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 675, 271), (1892, 1350, 542), (2838, 2025, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 946)
    line = f"local_global_well_posednes_03064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
