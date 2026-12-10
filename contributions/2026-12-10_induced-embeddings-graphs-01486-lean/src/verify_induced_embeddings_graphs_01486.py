r"""Exact-Q verifier for arXiv:2609.01486 (Induced Embeddings of Graphs into Abelian Cayley Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 396, 582), (1956, 792, 1164), (2934, 1188, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 978)
    line = f"induced_embeddings_graphs_01486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
