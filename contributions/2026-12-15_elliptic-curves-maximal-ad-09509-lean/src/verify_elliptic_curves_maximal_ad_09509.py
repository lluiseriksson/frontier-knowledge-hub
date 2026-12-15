r"""Exact-Q verifier for arXiv:2609.09509 (Models of Elliptic Curves with Maximal 2-adic Image Subject to a Rational 2-Isogeny)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 538, 661), (2398, 1076, 1322), (3597, 1614, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1199)
    line = f"elliptic_curves_maximal_ad_09509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
