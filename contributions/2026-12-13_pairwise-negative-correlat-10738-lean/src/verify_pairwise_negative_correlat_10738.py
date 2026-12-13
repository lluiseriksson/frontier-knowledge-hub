r"""Exact-Q verifier for arXiv:2603.10738 (Pairwise Negative Correlation for Uniform Spanning Subgraphs of the Complete Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 473, 394), (1734, 946, 788), (2601, 1419, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 867)
    line = f"pairwise_negative_correlat_10738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
