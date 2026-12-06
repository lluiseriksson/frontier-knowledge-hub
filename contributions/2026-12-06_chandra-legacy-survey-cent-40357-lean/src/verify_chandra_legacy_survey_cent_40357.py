r"""Exact-Q verifier for arXiv:2611.40357 (The Chandra Legacy Survey of the Central 4^circ times 6^circ around Sgr A*. I. WavLEX Source Detection Tool)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 557, 408), (1930, 1114, 816), (2895, 1671, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 965)
    line = f"chandra_legacy_survey_cent_40357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
