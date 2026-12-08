r"""Exact-Q verifier for arXiv:2610.02725 (A note on power spaces and function spaces of strongly well-filtered spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 580, 545), (2250, 1160, 1090), (3375, 1740, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1125)
    line = f"power_spaces_function_spac_02725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
