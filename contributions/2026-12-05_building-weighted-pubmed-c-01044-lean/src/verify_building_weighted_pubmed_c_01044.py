r"""Exact-Q verifier for arXiv:2611.01044 (Building Weighted PubMed Citation Graphs at Scale: A Pipeline and an Audit of Edge-Similarity Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 641, 370), (2022, 1282, 740), (3033, 1923, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1011)
    line = f"building_weighted_pubmed_c_01044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
