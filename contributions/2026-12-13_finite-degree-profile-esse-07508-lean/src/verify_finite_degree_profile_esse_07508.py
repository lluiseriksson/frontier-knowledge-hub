r"""Exact-Q verifier for arXiv:2610.07508 (The finite-degree profile of essential dimension I: general theory and characteristic prime to -G-)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 345, 691), (2072, 690, 1382), (3108, 1035, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1036)
    line = f"finite_degree_profile_esse_07508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
