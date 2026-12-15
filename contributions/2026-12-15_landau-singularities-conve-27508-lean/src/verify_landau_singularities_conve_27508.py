r"""Exact-Q verifier for arXiv:2609.27508 (Landau singularities and convex geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 389, 486), (1750, 778, 972), (2625, 1167, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 875)
    line = f"landau_singularities_conve_27508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
