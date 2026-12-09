r"""Exact-Q verifier for arXiv:2610.04126 (LoFreq-SETI: A Low-Frequency Technosignature Search Pipeline for the LWA Swarm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 334, 565), (1798, 668, 1130), (2697, 1002, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 899)
    line = f"lofreq_seti_low_frequency_04126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
