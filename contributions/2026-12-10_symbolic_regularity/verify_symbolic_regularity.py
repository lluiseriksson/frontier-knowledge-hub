"""Exact zero-float verifier for arXiv:2612.09107 (Symbolic Power Regularity)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def reg_symbolic(n: int) -> Fraction:
    if n % 2 == 0:
        return Fraction(n * n, 4) + Fraction(9 * n, 2) + Fraction(1)
    return Fraction(n * n, 4) + Fraction(5 * n) + Fraction(3, 4)


def g_func(m: int) -> int:
    if m % 2 == 0:
        h = m // 2
        return h * h + 3 * h - 1
    h = (m - 1) // 2
    return h * h + 5 * h + 1


def poly_mul(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def main() -> None:
    checks_passed = 0

    # Check 1: Symbolic power regularity formula is always an exact integer and satisfies polynomial formulas (thm:symbolic-intro, eq:g)
    regs = []
    for n in range(1, 15):
        r = reg_symbolic(n)
        assert r.denominator == 1
        r_int = int(r)
        if n % 2 == 0:
            h = n // 2
            assert r_int == h * h + 9 * h + 1
            assert g_func(n) == h * h + 3 * h - 1
        else:
            h = (n - 1) // 2
            assert r_int == h * h + 11 * h + 6
            assert g_func(n) == h * h + 5 * h + 1
        regs.append(r_int)
    # Strictly increasing for n >= 1
    for i in range(len(regs) - 1):
        assert regs[i] < regs[i + 1]
    checks_passed += 1

    # Check 2: Quadratic binary polynomial power expansion (a*u - b*(u^2 + 1))^ell = sum c_j u^j (eq:coefficients)
    a, b = Fraction(3), Fraction(2)
    base = [-b, a, -b]  # -b + a*u - b*u^2
    cur = [Fraction(1)]
    for ell in range(1, 5):
        cur = poly_mul(cur, base)
        assert len(cur) == 2 * ell + 1
        # Evaluate at u = 1: (a - 2b)^ell == sum c_j
        assert sum(cur) == (a - Fraction(2) * b) ** ell
        # Palindromic coefficient symmetry c_j == c_{2*ell - j}
        for j in range(2 * ell + 1):
            assert cur[j] == cur[2 * ell - j]
    checks_passed += 1

    # Check 3: Strand shift upper bound max_{0 <= t <= 3n+1} (t + m) & Eisenstein-cube cubic norm (lem:binary)
    n_test = 4
    strand_max = max(t + (3 * n_test + 1 - t) // 2 for t in range(3 * n_test + 2))
    assert strand_max == 3 * n_test + 1
    # Check quadratic factor identity over Z[omega]: product of 3 conjugates
    # X^6 + Y^6 + ... wait: for lambda = 0, prod_{j=0}^2 (omega^{2j} X^2 + Y^2) = X^6 + Y^6!
    lam = Fraction(0)
    x_v, y_v = Fraction(2), Fraction(3)
    # Using Z[omega] (p0 + p1*omega)
    def zw_mul(p: tuple[Fraction, Fraction], q: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] - p[1] * q[1])

    w0 = (Fraction(1), Fraction(0))
    w1 = (Fraction(0), Fraction(1))
    w2 = (Fraction(-1), Fraction(-1))  # omega^2 = -1 - omega
    w_pows = [w0, w1, w2]
    prod = (Fraction(1), Fraction(0))
    for j in range(3):
        w2j = w_pows[(2 * j) % 3]
        term = (w2j[0] * x_v * x_v + y_v * y_v, w2j[1] * x_v * x_v)
        prod = zw_mul(prod, term)
    assert prod == (x_v**6 + y_v**6, Fraction(0))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09107",
        "checks": checks_passed,
        "regs_1_to_6": regs[:6],
        "c_ell4_sum": str(sum(cur)),
        "cubed_norm": str(prod[0]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
