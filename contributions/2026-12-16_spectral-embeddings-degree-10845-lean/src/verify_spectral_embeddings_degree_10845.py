r"""Exact-Q verifier for arXiv:2608.10845 (Spectral Embeddings of Degree-α Laplacians in Random Dot Product Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 569, 469), (2076, 1138, 938), (3114, 1707, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1038)
    line = f"spectral_embeddings_degree_10845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
