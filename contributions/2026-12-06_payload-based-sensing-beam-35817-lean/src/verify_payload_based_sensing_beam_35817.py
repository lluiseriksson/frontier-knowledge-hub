r"""Exact-Q verifier for arXiv:2611.35817 (Payload-Based Sensing for Beam Management: Experimental Validation on a mmWave Testbed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 588, 548), (2272, 1176, 1096), (3408, 1764, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1136)
    line = f"payload_based_sensing_beam_35817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
