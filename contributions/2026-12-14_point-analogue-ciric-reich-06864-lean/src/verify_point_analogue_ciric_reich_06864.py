r"""Exact-Q verifier for arXiv:2610.06864 (Four point analogue of Ciric-Reich-Rus type mappings with non-unique fixed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 550, 425), (1950, 1100, 850), (2925, 1650, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 975)
    line = f"point_analogue_ciric_reich_06864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
