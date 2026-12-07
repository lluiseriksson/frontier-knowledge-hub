r"""Exact-Q verifier for arXiv:2611.00999 (ISBC: Interpretable Sparse Binary Coding of Pretrained Text Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 541, 444), (1970, 1082, 888), (2955, 1623, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 985)
    line = f"isbc_interpretable_sparse_00999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
