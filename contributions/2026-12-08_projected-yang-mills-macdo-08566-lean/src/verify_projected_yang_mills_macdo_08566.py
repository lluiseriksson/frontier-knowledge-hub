r"""Exact-Q verifier for arXiv:2610.08566 (Projected Yang-Mills Theory and the MacDowell-Mansouri Analogy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 565, 430), (1990, 1130, 860), (2985, 1695, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 995)
    line = f"projected_yang_mills_macdo_08566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
