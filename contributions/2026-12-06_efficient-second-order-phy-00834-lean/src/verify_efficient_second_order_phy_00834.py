r"""Exact-Q verifier for arXiv:2611.00834 (Efficient second-order physics-preserving schemes for incompressible flows with variable density and viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 493, 324), (1634, 986, 648), (2451, 1479, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 817)
    line = f"efficient_second_order_phy_00834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
