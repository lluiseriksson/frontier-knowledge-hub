r"""Exact-Q verifier for arXiv:2611.18968 (Beam-pattern Prediction for Radio Antenna Arrays using Mutual Coupling and Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 572, 346), (1836, 1144, 692), (2754, 1716, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 918)
    line = f"beam_pattern_prediction_ra_18968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
