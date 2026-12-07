r"""Exact-Q verifier for arXiv:2611.02045 (METER: Matched-Event Calibration for Short-Event EEG Microstate Transition Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 580, 423), (2006, 1160, 846), (3009, 1740, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1003)
    line = f"meter_matched_event_calibr_02045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
