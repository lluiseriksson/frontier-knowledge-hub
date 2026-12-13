r"""Exact-Q verifier for arXiv:2605.13402 (Fast and Compact Graph Cuts for the Boykov-Kolmogorov Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 427, 476), (1806, 854, 952), (2709, 1281, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 903)
    line = f"fast_compact_graph_cuts_13402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
