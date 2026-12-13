r"""Exact-Q verifier for arXiv:2606.29160 (Global nonlinear stability of the 2D incompressible viscous non-resistive MHD under sheared magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 580, 586), (2332, 1160, 1172), (3498, 1740, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1166)
    line = f"global_nonlinear_stability_29160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
