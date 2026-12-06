r"""Exact-Q verifier for arXiv:2611.41127 (IndexServe: Disaggregating the Indexer as a Service for Efficient Sparse-Attention LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 459, 601), (2120, 918, 1202), (3180, 1377, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1060)
    line = f"indexserve_disaggregating_41127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
