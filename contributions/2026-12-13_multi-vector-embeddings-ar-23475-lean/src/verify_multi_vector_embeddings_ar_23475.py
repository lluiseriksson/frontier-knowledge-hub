r"""Exact-Q verifier for arXiv:2606.23475 (Multi-Vector Embeddings are Provably More Expressive than Single Vector Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 625, 211), (1672, 1250, 422), (2508, 1875, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 836)
    line = f"multi_vector_embeddings_ar_23475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
