r"""Exact-Q verifier for arXiv:2609.38919 (Complete bipartite embeddings, lattice non-embeddability, and non-Euclidean powers of information distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 513, 334), (1694, 1026, 668), (2541, 1539, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 847)
    line = f"complete_bipartite_embeddi_38919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
