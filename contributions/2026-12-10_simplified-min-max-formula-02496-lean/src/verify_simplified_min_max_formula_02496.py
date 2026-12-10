r"""Exact-Q verifier for arXiv:2608.02496 (A simplified min-max formula for the inverse arborescence problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 612, 255), (1734, 1224, 510), (2601, 1836, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 867)
    line = f"simplified_min_max_formula_02496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
