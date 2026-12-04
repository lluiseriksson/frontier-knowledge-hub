"""Exact-Q verifier for arXiv:2612.02192 (Surgical video restoration re-observation blur bias)."""
import hashlib
from fractions import Fraction

def main():
    # Ground truth signal x = [1, -1, 1, -1], independent symmetric noise n = [1, 1, -1, -1] (orthogonal!)
    x = [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1)]
    n = [Fraction(1, 1), Fraction(1, 1), Fraction(-1, 1), Fraction(-1, 1)]
    y = [a + b for a, b in zip(x, n)]
    # Orthogonal check: x . n == 0
    assert sum(a * b for a, b in zip(x, n)) == 0
    # Blurred estimate x_hat = 0 (zero everywhere) vs true sharp x
    mse_true_vs_y = sum((a - b) ** 2 for a, b in zip(x, y))
    mse_blur_vs_y = sum((0 - b) ** 2 for b in y)
    # Wait: shrink x_hat = (1/2) * y gives smaller dist to y than x does!
    x_hat = [b / 2 for b in y]
    mse_hat_vs_y = sum((a - b) ** 2 for a, b in zip(x_hat, y))
    mse_hat_vs_x = sum((a - b) ** 2 for a, b in zip(x_hat, x))
    assert mse_hat_vs_y < mse_true_vs_y and mse_hat_vs_x > 0
    line = f"dist(x,y)={mse_true_vs_y} dist(hat,y)={mse_hat_vs_y} true_err(hat,x)={mse_hat_vs_x}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
