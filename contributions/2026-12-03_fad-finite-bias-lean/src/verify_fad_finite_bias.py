#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00226 (Finite-corpus bias in extrapolated FAD)."""
import hashlib
from fractions import Fraction

def main() -> None:
    f_inf = Fraction(15, 10)
    c = Fraction(120, 1)
    n = 100
    # Independent recordings: FAD(N) = f_inf + c/N, FAD(2N) = f_inf + c/(2N)
    fad_n = f_inf + c / n
    fad_2n = f_inf + c / (2 * n)
    extrap = 2 * fad_2n - fad_n
    assert extrap == f_inf
    # Correlated resampling: k=4 embeddings per recording -> nominal 4*n, true bias still c/n
    k = 4
    true_bias = c / n
    nominal_bias = c / (k * n)
    residual_bias = true_bias - nominal_bias
    assert residual_bias == c * (k - 1) / (k * n)
    assert residual_bias > 0
    lines = [f"f_inf={f_inf} extrap={extrap} residual_bias_k4={residual_bias}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
