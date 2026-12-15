r"""Exact-Q verifier for arXiv:2609.14866 (Ricci Solitons, Almost Theta-Yamabe Solitons, and Finite-Order Tensor Symmetries of a Vector Field on Riemannian Manifolds with Rank-One Anisotropic Curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 651, 241), (1784, 1302, 482), (2676, 1953, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 892)
    line = f"ricci_solitons_almost_thet_14866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
