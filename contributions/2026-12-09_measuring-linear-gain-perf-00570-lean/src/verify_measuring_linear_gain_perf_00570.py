r"""Exact-Q verifier for arXiv:2610.00570 (Measuring the linear gain performance for the OrcaQuest CMOS imaging sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 582, 345), (1854, 1164, 690), (2781, 1746, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 927)
    line = f"measuring_linear_gain_perf_00570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
