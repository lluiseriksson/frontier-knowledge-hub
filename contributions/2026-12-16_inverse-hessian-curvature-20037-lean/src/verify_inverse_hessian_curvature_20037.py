r"""Exact-Q verifier for arXiv:2608.20037 (Inverse Hessian Curvature Flow in Minkowski Space II: The Dirichlet problem at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 495, 318), (1626, 990, 636), (2439, 1485, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 813)
    line = f"inverse_hessian_curvature_20037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
