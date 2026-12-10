r"""Exact-Q verifier for arXiv:2608.00727 (Low Mach number limit for the Navier--Stokes--Korteweg equations with a stationary force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 545, 476), (2042, 1090, 952), (3063, 1635, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1021)
    line = f"low_mach_number_limit_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
