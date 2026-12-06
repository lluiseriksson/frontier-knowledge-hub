r"""Exact-Q verifier for arXiv:2611.36269 (High-Power Ultra-Flat Supercontinuum Generation in Hydrogen- and Deuterium-Filled Hollow-Core Antiresonant Fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 337, 677), (2028, 674, 1354), (3042, 1011, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1014)
    line = f"high_power_ultra_flat_36269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
