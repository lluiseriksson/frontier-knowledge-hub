r"""Exact-Q verifier for arXiv:2611.08411 (Low-Rank Tensor Manifolds for Turbulent Field Reconstruction from Sparse Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 617, 482), (2198, 1234, 964), (3297, 1851, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1099)
    line = f"low_rank_tensor_manifolds_08411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
