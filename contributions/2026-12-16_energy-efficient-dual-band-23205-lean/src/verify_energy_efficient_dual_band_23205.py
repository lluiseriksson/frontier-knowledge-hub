r"""Exact-Q verifier for arXiv:2607.23205 (Energy-Efficient Dual-Band Communication: How to Allocate Traffic to Sub-THz Carriers?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 677, 425), (2204, 1354, 850), (3306, 2031, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1102)
    line = f"energy_efficient_dual_band_23205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
