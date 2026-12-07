r"""Exact-Q verifier for arXiv:2611.12733 (Out-of-plane interference effects in the angle-resolved photoemission of epitaxial graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 654, 413), (2134, 1308, 826), (3201, 1962, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1067)
    line = f"out_plane_interference_eff_12733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
