"""Exact-Q verifier for arXiv:2612.00208 (Conditionally affine CIR square-root diffusion Feller boundary margin 2*k*th >= s^2)."""
import hashlib

def main():
    kappa, theta, sigma = 5, 12, 8
    lhs = 2 * kappa * theta
    rhs = sigma * sigma
    assert lhs == 120 >= 64 == rhs and lhs - rhs == 56
    line = f"feller_2kt={lhs} sigma_sq={rhs} margin={lhs - rhs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
