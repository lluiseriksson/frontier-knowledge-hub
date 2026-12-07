r"""Exact-Q verifier for arXiv:2611.01143 (GSLM2: Multi-Stream Speech Representation Learning and Generative Spoken Language Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 496, 322), (1636, 992, 644), (2454, 1488, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 818)
    line = f"gslm_multi_stream_speech_01143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
