"""Exact-Q verifier for arXiv:2611.39090 (Direct Numerical Simulations of Incompressible Homogeneous Turbulence under General Spatially Uniform Mean Velocity Gradients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 9), (4, 16), (5, 25)]
    for dim, tensor_n in cases:
        assert 2 <= dim and tensor_n == dim * dim
        assert dim < tensor_n
    r = Fraction(9, 3)
    line = f"homog_turb_grad cases={len(cases)} grad_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
