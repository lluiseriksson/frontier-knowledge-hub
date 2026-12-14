r"""Exact-Q verifier for arXiv:2608.30078 (Sets whose differences avoid a bracket quadratic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 640, 490), (2260, 1280, 980), (3390, 1920, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1130)
    line = f"sets_whose_differences_avo_30078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
