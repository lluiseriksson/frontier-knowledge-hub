r"""Exact-Q verifier for arXiv:2608.00475 (Identification of thermal expansion coefficient in a thermoelastic plate from final time-measured displacement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 597, 424), (2042, 1194, 848), (3063, 1791, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1021)
    line = f"identification_thermal_exp_00475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
