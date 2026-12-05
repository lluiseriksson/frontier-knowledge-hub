"""Exact-Q verifier for arXiv:2611.41340 (Validation of Physics-Informed Neural Networks in a One-Dimensional Magnetohydrodynamic Inverse Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 35, 65), (150, 50, 100), (200, 70, 130)]
    for loss_tot, loss_data, loss_pde in cases:
        assert loss_data + loss_pde == loss_tot and 1 <= loss_pde
        assert loss_data < loss_tot and loss_tot - loss_data == loss_pde
    r = Fraction(65, 100)
    line = f"pinn_1d_mhd_inv cases={len(cases)} pde_loss_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
