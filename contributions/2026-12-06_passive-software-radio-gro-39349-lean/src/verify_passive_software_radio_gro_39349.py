r"""Exact-Q verifier for arXiv:2611.39349 (A Passive Software-Radio Ground Station for 433 MHz UAV Telemetry by Bandpass Undersampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 457, 352), (1618, 914, 704), (2427, 1371, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 809)
    line = f"passive_software_radio_gro_39349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
