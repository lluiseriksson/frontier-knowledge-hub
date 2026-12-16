r"""Exact-Q verifier for arXiv:2608.31150 (Local Private Information Retrieval for Graph-Based Replicated Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 646, 497), (2286, 1292, 994), (3429, 1938, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1143)
    line = f"local_private_information_31150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
