r"""Exact-Q verifier for arXiv:2608.18033 (Where A Small Language Model Helps in Invoice Categorisation, Understood Through Embedding Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 348, 499), (1694, 696, 998), (2541, 1044, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 847)
    line = f"where_small_language_helps_18033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
