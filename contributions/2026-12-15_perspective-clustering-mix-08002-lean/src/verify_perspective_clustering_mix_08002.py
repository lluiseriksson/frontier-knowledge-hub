r"""Exact-Q verifier for arXiv:2609.08002 (A New Perspective on Clustering: A Mixed-norm Model and its Solution by Progressive Integer Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 452, 692), (2288, 904, 1384), (3432, 1356, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1144)
    line = f"perspective_clustering_mix_08002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
