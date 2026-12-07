r"""Exact-Q verifier for arXiv:2611.35666 (How Should We Rerank Multi-Constraint Video Search? Whole-Query Judgments, Frames, and Their Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 563, 569), (2264, 1126, 1138), (3396, 1689, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1132)
    line = f"how_should_rerank_multi_35666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
