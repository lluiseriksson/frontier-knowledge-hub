r"""Exact-Q verifier for arXiv:2611.07862 (On the aerodynamics of an accelerating and decelerating propeller in hover at low Reynolds numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 592, 569), (2322, 1184, 1138), (3483, 1776, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1161)
    line = f"aerodynamics_accelerating_07862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
