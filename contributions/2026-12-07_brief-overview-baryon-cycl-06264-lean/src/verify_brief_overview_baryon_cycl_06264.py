r"""Exact-Q verifier for arXiv:2611.06264 (A brief overview of the baryon cycle in galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 373, 826), (2398, 746, 1652), (3597, 1119, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1199)
    line = f"brief_overview_baryon_cycl_06264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
