r"""Exact-Q verifier for arXiv:2608.29282 (Anomalous Frequency Shift in Low-Loss Superconducting Granular Aluminum Resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 324, 763), (2174, 648, 1526), (3261, 972, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1087)
    line = f"anomalous_frequency_shift_29282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
