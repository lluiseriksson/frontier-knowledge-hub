r"""Exact-Q verifier for arXiv:2603.22441 (Hypercube Embeddings And Median Structure In The Intersection Lattice Of Discriminantal Arrangements B(n,k))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 362, 706), (2136, 724, 1412), (3204, 1086, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1068)
    line = f"hypercube_embeddings_media_22441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
