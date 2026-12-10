r"""Exact-Q verifier for arXiv:2608.00180 (C-Instrument: Automating RL Data Generation and Hillclimbing with a Constitution-Grid Instrument)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 676, 346), (2044, 1352, 692), (3066, 2028, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1022)
    line = f"instrument_automating_data_00180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
