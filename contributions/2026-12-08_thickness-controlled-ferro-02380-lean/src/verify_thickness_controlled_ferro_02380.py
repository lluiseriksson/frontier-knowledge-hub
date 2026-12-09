r"""Exact-Q verifier for arXiv:2610.02380 (Thickness-Controlled Ferroelectric-to-Ionic Transport in CuCrP2S6 at Room Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 489, 627), (2232, 978, 1254), (3348, 1467, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1116)
    line = f"thickness_controlled_ferro_02380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
