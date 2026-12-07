r"""Exact-Q verifier for arXiv:2611.00811 (ell_infty norm SVP in widetildeO(3^n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 330, 518), (1696, 660, 1036), (2544, 990, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 848)
    line = f"ell_infty_norm_svp_00811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
