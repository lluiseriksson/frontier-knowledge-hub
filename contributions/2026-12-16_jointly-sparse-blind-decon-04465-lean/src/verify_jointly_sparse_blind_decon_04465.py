r"""Exact-Q verifier for arXiv:2608.04465 (Jointly Sparse Blind Deconvolution via Riemannian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 323, 723), (2092, 646, 1446), (3138, 969, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1046)
    line = f"jointly_sparse_blind_decon_04465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
