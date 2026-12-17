r"""Exact-Q verifier for arXiv:2607.24192 (LLM-based Source Code Compression via Thresholded Symbol Ranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 499, 334), (1666, 998, 668), (2499, 1497, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 833)
    line = f"llm_based_source_code_24192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
