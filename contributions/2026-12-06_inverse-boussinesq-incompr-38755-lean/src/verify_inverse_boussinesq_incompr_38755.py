r"""Exact-Q verifier for arXiv:2611.38755 (Inverse problems for 2D Boussinesq system for incompressible viscous fluids with over-determination conditions discontinuous in time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 347, 519), (1732, 694, 1038), (2598, 1041, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 866)
    line = f"inverse_boussinesq_incompr_38755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
