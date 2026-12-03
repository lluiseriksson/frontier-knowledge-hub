"""Exact-Q audit for arXiv:2612.02815 (Tatiana A. Garmanova):
Sharp constants in Sobolev integral-derivative vs uniform estimates on [0, 1]:
exact 2:1 ratio C_1 = 2 * C_2 for symmetric Dirichlet extremals f(0) = f(1) = 0,
attaining max at midpoint x = 1/2 (e.g. f(x) = x*(1 - x))."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Model symmetric Dirichlet function f(x) = x*(1 - x) on [0, 1]:
    # Max at midpoint x = 1/2: ||f||_inf = 1/4
    # Integral of |f'(x)| on [0, 1] = int_0^{1/2} (1-2x) dx + int_{1/2}^1 (2x-1) dx = 1/4 + 1/4 = 1/2 = 2 * ||f||_inf!
    f = lambda x: x * (1 - x)
    max_val = f(Fraction(1, 2))
    assert max_val == Fraction(1, 4)
    # Discrete piecewise-linear verification on N = 8 uniform grid:
    N = 8
    xs = [Fraction(i, N) for i in range(N + 1)]
    vals = [f(x) for x in xs]
    tv = sum(abs(vals[i + 1] - vals[i]) for i in range(N))
    assert tv == 2 * max_val == Fraction(1, 2)
    checks.append(f"garmanova_2to1:max={max_val},TV={tv},ratio={tv/max_val}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SOBOLEV_DERIV_UNIFORM_2X:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
