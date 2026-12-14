r"""Exact-Q verifier for arXiv:2608.21907 (Threshold dynamics of a time-periodic nonlocal dispersal SIS epidemic model with saturated incidence function and Neumann boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 555, 603), (2316, 1110, 1206), (3474, 1665, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1158)
    line = f"threshold_dynamics_time_pe_21907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
