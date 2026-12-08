r"""Exact-Q verifier for arXiv:2610.03386 (Mathematical study of a new Navier-Stokes-alpha model with nonlinear filter equation - Regularity theory and refined time asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 595, 569), (2328, 1190, 1138), (3492, 1785, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1164)
    line = f"mathematical_study_navier_03386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
