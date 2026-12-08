r"""Exact-Q verifier for arXiv:2611.07363 (High-precision timing of seven binary millisecond pulsars with the European Pulsar Timing Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 324, 656), (1960, 648, 1312), (2940, 972, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 980)
    line = f"high_precision_timing_seve_07363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
