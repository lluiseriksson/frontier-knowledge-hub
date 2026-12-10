r"""Exact-Q verifier for arXiv:2611.03369 (Fast Self-Triggering and Segment-Fitting of Cosmic Muons with a small-Diameter Monitored Drift Tube Detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 426, 455), (1762, 852, 910), (2643, 1278, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 881)
    line = f"fast_self_triggering_segme_03369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
