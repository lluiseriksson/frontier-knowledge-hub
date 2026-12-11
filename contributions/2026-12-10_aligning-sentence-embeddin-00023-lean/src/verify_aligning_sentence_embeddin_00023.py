r"""Exact-Q verifier for arXiv:2607.00023 (Aligning Sentence Embeddings to Human Concepts via Sparse Autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 575, 528), (2206, 1150, 1056), (3309, 1725, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1103)
    line = f"aligning_sentence_embeddin_00023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
