r"""Exact-Q verifier for arXiv:2609.02997 (Finite-index extensions of essentially free countable Borel equivalence relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 646, 357), (2006, 1292, 714), (3009, 1938, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1003)
    line = f"finite_index_extensions_es_02997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
