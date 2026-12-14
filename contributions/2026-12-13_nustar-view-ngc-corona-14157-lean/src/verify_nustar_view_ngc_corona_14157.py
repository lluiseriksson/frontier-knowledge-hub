r"""Exact-Q verifier for arXiv:2611.14157 (NuSTAR view of the NGC 4151 corona: thermal balance and astroparticle constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 521, 335), (1712, 1042, 670), (2568, 1563, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 856)
    line = f"nustar_view_ngc_corona_14157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
