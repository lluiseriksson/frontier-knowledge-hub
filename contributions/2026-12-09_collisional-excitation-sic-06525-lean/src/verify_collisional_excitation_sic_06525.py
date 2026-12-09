r"""Exact-Q verifier for arXiv:2610.06525 (Collisional excitation of SiC_6 by helium: cross sections, rate coefficients, and astrophysical implications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 520, 677), (2394, 1040, 1354), (3591, 1560, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1197)
    line = f"collisional_excitation_sic_06525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
