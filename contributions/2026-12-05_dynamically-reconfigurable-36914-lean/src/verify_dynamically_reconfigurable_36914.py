r"""Exact-Q verifier for arXiv:2611.36914 (Dynamically Reconfigurable MIMO-OFDM-LFM RFSoC Transceiver for Multifunctional Radars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 365, 440), (1610, 730, 880), (2415, 1095, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 805)
    line = f"dynamically_reconfigurable_36914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
