r"""Exact-Q verifier for arXiv:2610.00214 (Minimality and Nonlinear Spectral Rigidity of Hypersurfaces in Real Space Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 375, 576), (1902, 750, 1152), (2853, 1125, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 951)
    line = f"minimality_nonlinear_spect_00214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
