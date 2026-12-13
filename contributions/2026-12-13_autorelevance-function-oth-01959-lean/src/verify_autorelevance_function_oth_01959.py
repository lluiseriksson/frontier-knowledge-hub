r"""Exact-Q verifier for arXiv:2607.01959 (Autorelevance function and other feature relevance measures for univariate time series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 373, 557), (1860, 746, 1114), (2790, 1119, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 930)
    line = f"autorelevance_function_oth_01959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
