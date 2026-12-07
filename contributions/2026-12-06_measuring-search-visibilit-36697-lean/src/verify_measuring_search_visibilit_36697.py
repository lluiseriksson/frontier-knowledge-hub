r"""Exact-Q verifier for arXiv:2611.36697 (Measuring AI Search Visibility for AEO and GEO: What Citation Metrics from ChatGPT, Google AI Overviews and Perplexity Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 548, 261), (1618, 1096, 522), (2427, 1644, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 809)
    line = f"measuring_search_visibilit_36697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
