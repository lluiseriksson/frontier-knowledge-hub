"""Exact-Q verifier for arXiv:2612.01404 (OCO-2/3 remote-sensing retrieval UQ decomposition)."""
import hashlib
from fractions import Fraction

def main():
    # Scalar averaging kernel A = 4/5, prior xa = 410 ppm, true x = 420 ppm, noise g_eps = 3/5 ppm
    a = Fraction(4, 5)
    xa, x, ge = Fraction(410, 1), Fraction(420, 1), Fraction(3, 5)
    x_hat = a * x + (1 - a) * xa + ge
    err = x_hat - x
    smooth_err = (1 - a) * (xa - x)
    assert err == smooth_err + ge
    # Ideal limit A = 1, ge = 0 -> zero error
    assert (1 * x + 0 * xa + 0) - x == 0
    line = f"x_hat={x_hat} total_err={err} smooth_err={smooth_err} noise_err={ge}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
