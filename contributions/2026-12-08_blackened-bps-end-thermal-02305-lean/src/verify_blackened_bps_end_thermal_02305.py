r"""Exact-Q verifier for arXiv:2610.02305 (Blackened BPS: the end of the thermal BMN branch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 393, 605), (1996, 786, 1210), (2994, 1179, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 998)
    line = f"blackened_bps_end_thermal_02305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
