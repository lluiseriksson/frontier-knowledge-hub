#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01872 (MAMS platform trial shared control & surrogate)."""
import hashlib
from fractions import Fraction

def main() -> None:
    n = 120
    lines = []
    for k in [2, 3, 4, 6]:
        shared = (k + 1) * n
        separate = 2 * k * n
        saved = separate - shared
        assert saved == (k - 1) * n
        assert shared < separate
        lines.append(f"K={k}: shared={shared} sep={separate} saved_frac={Fraction(saved, separate)}")
    # Surrogate correlation rho = 4/5 -> 64% variance explained, residual = 36%
    rho = Fraction(4, 5)
    rem = 1 - rho * rho
    assert rem == Fraction(9, 25)
    lines.append(f"rho={rho} residual_var_factor={rem}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
