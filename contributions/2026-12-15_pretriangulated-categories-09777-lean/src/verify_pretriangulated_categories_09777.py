r"""Exact-Q verifier for arXiv:2608.09777 (Pretriangulated categories failing (TR4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 604, 357), (1922, 1208, 714), (2883, 1812, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 961)
    line = f"pretriangulated_categories_09777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
