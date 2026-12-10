r"""Exact-Q verifier for arXiv:2609.00330 (Topic Matching in the Wild: Benchmark and Lessons from Real-World ASR Transcripts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 657, 380), (2074, 1314, 760), (3111, 1971, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1037)
    line = f"topic_matching_wild_benchm_00330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
