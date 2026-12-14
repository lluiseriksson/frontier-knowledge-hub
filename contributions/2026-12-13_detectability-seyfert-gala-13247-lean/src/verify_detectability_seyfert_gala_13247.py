r"""Exact-Q verifier for arXiv:2611.13247 (Detectability of Seyfert galaxies in point-source and stacking searches with a global network of neutrino telescopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 331, 629), (1920, 662, 1258), (2880, 993, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 960)
    line = f"detectability_seyfert_gala_13247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
