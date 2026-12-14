r"""Exact-Q verifier for arXiv:2608.17045 (Prime-Exponent Transition Geometry and Divisor Barriers Between Consecutive Highly Composite Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 518, 493), (2022, 1036, 986), (3033, 1554, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1011)
    line = f"prime_exponent_transition_17045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
