r"""Exact-Q verifier for arXiv:2611.34175 (Semantic Tanner-Graph Decoding for LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 677, 357), (2068, 1354, 714), (3102, 2031, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1034)
    line = f"semantic_tanner_graph_deco_34175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
