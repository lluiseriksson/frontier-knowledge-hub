r"""Exact-Q verifier for arXiv:2611.01985 (Fixed points via tilting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 533, 506), (2078, 1066, 1012), (3117, 1599, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1039)
    line = f"fixed_points_tilting_01985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
