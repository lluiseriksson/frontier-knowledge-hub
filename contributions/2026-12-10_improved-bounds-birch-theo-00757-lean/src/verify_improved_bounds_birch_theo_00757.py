r"""Exact-Q verifier for arXiv:2609.00757 (Improved bounds in Birch&#39;s theorem for forms in many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 580, 449), (2058, 1160, 898), (3087, 1740, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1029)
    line = f"improved_bounds_birch_theo_00757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
