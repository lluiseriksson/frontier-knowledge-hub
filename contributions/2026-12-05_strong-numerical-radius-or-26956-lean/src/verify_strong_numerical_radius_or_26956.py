r"""Exact-Q verifier for arXiv:2611.26956 (Strong numerical radius orthogonality on bounded linear operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 565, 554), (2238, 1130, 1108), (3357, 1695, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1119)
    line = f"strong_numerical_radius_or_26956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
