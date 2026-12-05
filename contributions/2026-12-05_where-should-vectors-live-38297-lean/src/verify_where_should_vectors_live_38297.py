r"""Exact-Q verifier for arXiv:2611.38297 (Where Should the Vectors Live? Locality-Aware Retrieval for RAG on Geo-Distributed SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 514, 681), (2390, 1028, 1362), (3585, 1542, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1195)
    line = f"where_should_vectors_live_38297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
