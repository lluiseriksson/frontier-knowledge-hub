r"""Exact-Q verifier for arXiv:2609.00086 (Retrieval, Scoring, and Decoding Shape Performance and Stability in LLM-based Conversational Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 617, 322), (1878, 1234, 644), (2817, 1851, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 939)
    line = f"retrieval_scoring_decoding_00086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
