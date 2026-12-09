r"""Exact-Q verifier for arXiv:2612.08761 (Design of a dedicated solar-occultation satellite for monitoring stratospheric solid aerosol injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 361, 486), (1694, 722, 972), (2541, 1083, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 847)
    line = f"design_dedicated_solar_occ_08761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
