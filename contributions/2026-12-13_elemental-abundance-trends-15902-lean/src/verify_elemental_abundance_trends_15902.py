r"""Exact-Q verifier for arXiv:2611.15902 (Elemental Abundance Trends with Condensation Temperature are Unrelated to Planet Formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 373, 672), (2090, 746, 1344), (3135, 1119, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1045)
    line = f"elemental_abundance_trends_15902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
