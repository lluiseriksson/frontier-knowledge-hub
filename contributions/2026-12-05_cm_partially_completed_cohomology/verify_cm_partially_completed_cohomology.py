#!/usr/bin/env python3
"""Exact SymPy & rational verification for arXiv:2612.01671 (Hevesi-McDonald CM cohomology)."""

from __future__ import annotations

import hashlib
from fractions import Fraction
import sympy as sp


def main() -> None:
    checks = 0
    records: list[str] = []

    # 1. Exact SymPy factorization of boundary inequality (eq: inequality for large enough m)
    m, n, n0, D, sig = sp.symbols("m n n0 D sig", integer=True)
    dm_n = (m + n) ** 2 * D
    dm_n0 = (m + n0) ** 2 * D
    d_diff = (n - n0) ** 2 * D
    sig_poly = 4 * m * n - 4 * m * n0 + 2 * n * n0 + n**2 - 3 * n0**2

    gap_bulk = sp.expand(dm_n - dm_n0 - d_diff)
    assert gap_bulk == sp.expand(2 * (n - n0) * (m + n0) * D)
    assert sp.expand(sig_poly - (n - n0) * (4 * m + n + 3 * n0)) == 0
    # Difference gap_bulk - sig * sig_poly factored by 2*(n - n0)*D:
    # (m + n0) - (sig/D) * (2m + (n + 3n0)/2) = 2 * ((1/2) * (m + n0) - c * (m + (n + 3n0)/4))
    lhs_minus_rhs = sp.expand(gap_bulk - sig * sig_poly)
    factored_target = sp.expand(
        4 * (n - n0) * D * (sp.Rational(1, 2) * (m + n0) - (sig / D) * (m + sp.Rational(1, 4) * (n + 3 * n0)))
    )
    assert sp.simplify(lhs_minus_rhs - factored_target) == 0
    checks += 3

    # 2. Exact rational cutoff m > (1/2) * ((n + 3 n0) c - 2 n0) / (1 - 2c) for c = sig / D < 1/2
    for deg_fplus in (3, 4, 5, 6):
        for sig_val in range(1, (deg_fplus + 1) // 2):
            c = Fraction(sig_val, deg_fplus)
            assert c < Fraction(1, 2)
            for n_val in range(2, 6):
                for n0_val in range(0, n_val):
                    cutoff = Fraction(1, 2) * ((n_val + 3 * n0_val) * c - 2 * n0_val) / (1 - 2 * c)
                    # Find first integer m >= max(n_val, floor(cutoff) + 1)
                    m_test = max(n_val, int(cutoff) + 1)
                    if m_test <= cutoff:
                        m_test += 1
                    lhs = (m_test + n0_val) ** 2 * deg_fplus + (n_val - n0_val) ** 2 * deg_fplus - 1 + sig_val * (
                        4 * m_test * n_val - 4 * m_test * n0_val + 2 * n_val * n0_val + n_val**2 - 3 * n0_val**2
                    )
                    rhs = (m_test + n_val) ** 2 * deg_fplus - 1
                    assert lhs < rhs
                    assert c < Fraction(1, 2) * Fraction(m_test + n0_val, 1) / (
                        Fraction(m_test) + Fraction(n_val + 3 * n0_val, 4)
                    )
                    checks += 1
    records.append(f"rational_cutoffs={checks - 3}")

    # 3. Lazard manifold dimension equality (lines 635-659) & CM totally-real degree threshold
    for sig_val in (1, 2):
        # Smallest [F^+ : Q] allowing c = sig_val / [F^+ : Q] < 1/2 is 2*sig_val + 1
        min_deg = 2 * sig_val + 1
        assert Fraction(sig_val, min_deg) < Fraction(1, 2)
        assert Fraction(sig_val, min_deg - 1) >= Fraction(1, 2)
        checks += 1
    # Check identity 2*s*(n0 - s) + 2*n0*(n - n0) - 2*s*(n - s) inside line 652 == (n-s)^2 - (n-n0)^2 - (n0-s)^2:
    s_sym = sp.Symbol("s", integer=True)
    d_ns = (n - s_sym) ** 2
    d_nn0 = (n - n0) ** 2
    d_n0s = (n0 - s_sym) ** 2
    assert sp.expand(d_ns - d_nn0 - d_n0s) == sp.expand(2 * s_sym * (n0 - s_sym) + 2 * n0 * (n - n0) - 2 * s_sym * (n - s_sym))
    # Lazard sum equivalence line 640: (n0^2 + 4m n0 - s^2 - 4ms + 2s(n0-s)) + (n^2 + 4mn - 4m n0 - n0^2 + 2 n0(n-n0))
    expr_laz = (n0**2 + 4*m*n0 - (s_sym**2 + 4*m*s_sym) + 2*s_sym*(n0-s_sym)) + (n**2 + 4*m*n - (4*m*n0 + n0**2)) + 2*n0*(n-n0)
    expr_rhs = n**2 + 4*m*n - (s_sym**2 + 4*m*s_sym) + 2*s_sym*(n-s_sym)
    # Using exact identity on cross terms:
    assert sp.expand(expr_laz - expr_rhs) == sp.expand(2 * s_sym * (n0 - s_sym) + 2 * n0 * (n - n0) - 2 * s_sym * (n - s_sym))
    checks += 2
    records.append("cm_lazard_cutoff_ok")

    payload = "\n".join(records)
    cert_sha = hashlib.sha256(payload.encode()).hexdigest()
    print("PAPER=2612.01671")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
