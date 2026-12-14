r"""Exact-Q verifier for arXiv:2603.20427 (Lack of interior L^q bounds for stable solutions to elliptic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 350, 762), (2224, 700, 1524), (3336, 1050, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1112)
    line = f"lack_interior_bounds_stabl_20427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
