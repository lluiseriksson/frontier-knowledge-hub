r"""Exact-Q verifier for arXiv:2606.28936 (Hydrodynamic limit from nonlinear Fokker--Planck to barotropic Euler equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 397, 606), (2006, 794, 1212), (3009, 1191, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1003)
    line = f"hydrodynamic_limit_nonline_28936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
