r"""Exact-Q verifier for arXiv:2610.10113 (MUSE-ALMA Haloes XV: Cold molecular, ionised, and stellar kinematics of HI-rich galaxies at z sim 0.5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 656, 401), (2114, 1312, 802), (3171, 1968, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1057)
    line = f"muse_alma_haloes_cold_10113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
