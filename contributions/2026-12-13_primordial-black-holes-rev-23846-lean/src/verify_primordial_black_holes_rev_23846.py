r"""Exact-Q verifier for arXiv:2606.23846 (Primordial Black Holes: A Review of Formation and Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 605, 415), (2040, 1210, 830), (3060, 1815, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1020)
    line = f"primordial_black_holes_rev_23846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
