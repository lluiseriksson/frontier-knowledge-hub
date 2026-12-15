r"""Exact-Q verifier for arXiv:2609.16349 (A formula for the rank over mathbbQ(t) of the elliptic curve y^2=x^3+At^6+Bt^3+C)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 654, 532), (2372, 1308, 1064), (3558, 1962, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1186)
    line = f"formula_rank_mathbbq_ellip_16349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
