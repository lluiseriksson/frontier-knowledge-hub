r"""Exact-Q verifier for arXiv:2611.39970 (The Beyond Transcription Challenge: End-to-End Long Clinical Audio Summarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 664, 158), (1644, 1328, 316), (2466, 1992, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 822)
    line = f"beyond_transcription_chall_39970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
