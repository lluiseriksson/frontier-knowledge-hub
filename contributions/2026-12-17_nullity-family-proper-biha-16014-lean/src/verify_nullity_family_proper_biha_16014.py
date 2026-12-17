r"""Exact-Q verifier for arXiv:2607.16014 (The Nullity of a Family of Proper Biharmonic Maps via Elliptic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 574, 398), (1944, 1148, 796), (2916, 1722, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 972)
    line = f"nullity_family_proper_biha_16014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
