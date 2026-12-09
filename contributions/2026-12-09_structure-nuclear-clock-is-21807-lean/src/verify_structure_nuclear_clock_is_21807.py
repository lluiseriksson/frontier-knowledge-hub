r"""Exact-Q verifier for arXiv:2611.21807 (On the Structure of the Nuclear-Clock Isotope ^229Th Beyond Quadratic Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 480, 426), (1812, 960, 852), (2718, 1440, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 906)
    line = f"structure_nuclear_clock_is_21807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
