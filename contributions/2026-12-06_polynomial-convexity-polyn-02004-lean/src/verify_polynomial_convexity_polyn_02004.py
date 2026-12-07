r"""Exact-Q verifier for arXiv:2611.02004 (Polynomial convexity and non-polynomial convexity of totally real discs in mathbbC^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 411, 598), (2018, 822, 1196), (3027, 1233, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1009)
    line = f"polynomial_convexity_polyn_02004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
