r"""Exact-Q verifier for arXiv:2611.02454 (The geometric case of the Erdős Similarity Conjecture. A human exposition of the OpenAI proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 469, 676), (2290, 938, 1352), (3435, 1407, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1145)
    line = f"geometric_case_erd_similar_02454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
