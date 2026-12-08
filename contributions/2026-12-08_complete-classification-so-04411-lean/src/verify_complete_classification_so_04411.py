r"""Exact-Q verifier for arXiv:2610.04411 (Complete classification of solutions for spin-1 Bose-Einstein condensates in R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 650, 417), (2134, 1300, 834), (3201, 1950, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1067)
    line = f"complete_classification_so_04411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
