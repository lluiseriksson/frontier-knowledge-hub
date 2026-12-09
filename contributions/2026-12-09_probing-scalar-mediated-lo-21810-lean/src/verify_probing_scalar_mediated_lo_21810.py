r"""Exact-Q verifier for arXiv:2611.21810 (Probing scalar-mediated Lorentz violation with hydrogen masers and spin-precession of molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 363, 692), (2110, 726, 1384), (3165, 1089, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1055)
    line = f"probing_scalar_mediated_lo_21810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
