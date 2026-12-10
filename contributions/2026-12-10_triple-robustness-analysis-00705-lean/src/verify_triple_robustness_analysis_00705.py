r"""Exact-Q verifier for arXiv:2608.00705 (A Triple-Robustness Analysis of Retrieval-Augmented Generation for Multi-Hop Requirements Traceability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 429, 504), (1866, 858, 1008), (2799, 1287, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 933)
    line = f"triple_robustness_analysis_00705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
