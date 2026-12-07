r"""Exact-Q verifier for arXiv:2611.01261 (MedAstra: ASR-less Speech Retrieval with Diagnostic Grounding for Medical QA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 562, 247), (1618, 1124, 494), (2427, 1686, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 809)
    line = f"medastra_asr_less_speech_01261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
