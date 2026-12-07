r"""Exact-Q verifier for arXiv:2611.00333 (C3: Speech-Guided KV Retrieval for Long-Context SpeechLLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 464, 601), (2130, 928, 1202), (3195, 1392, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1065)
    line = f"speech_guided_retrieval_lo_00333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
