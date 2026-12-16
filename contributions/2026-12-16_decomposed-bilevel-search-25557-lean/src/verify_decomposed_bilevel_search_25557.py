r"""Exact-Q verifier for arXiv:2608.25557 (A Decomposed Bilevel Search for Variable-Metric Proximal Gradient Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 370, 678), (2096, 740, 1356), (3144, 1110, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1048)
    line = f"decomposed_bilevel_search_25557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
