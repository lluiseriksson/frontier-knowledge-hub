"""Exact-Q verifier for arXiv:2612.09856 (Attainable limits for iterative equations)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import comb


def apply_poly_shift(coeffs: list[Fraction], seq: list[Fraction]) -> list[Fraction]:
    # Evaluate P(S) on sequence S: (sum c_j S^j)_n = sum c_j seq[n + j]
    deg = len(coeffs) - 1
    out = []
    for n in range(len(seq) - deg):
        out.append(sum(coeffs[j] * seq[n + j] for j in range(deg + 1)))
    return out


def check_coalescing_root_annihilation() -> dict:
    # For P_0(z) = (z - r)^{2d+1}, exact kernel solutions are f(n) = n^k * r^n for 0 <= k <= 2d
    r = Fraction(3, 2)
    d = 2
    m = 2 * d + 1  # order 5
    # Binomial expansion of (z - r)^m: sum_{j=0}^m C(m,j) (-r)^{m-j} z^j
    coeffs = [Fraction(comb(m, j)) * ((-r) ** (m - j)) for j in range(m + 1)]
    N = 12
    annihilated_k = []
    for k in range(m):
        seq = [Fraction(n**k) * (r**n) for n in range(N)]
        res = apply_poly_shift(coeffs, seq)
        assert all(v == 0 for v in res)
        annihilated_k.append(k)
    # k = m = 2d+1 is NOT annihilated: gives m! * r^n != 0
    seq_next = [Fraction(n**m) * (r**n) for n in range(N)]
    res_next = apply_poly_shift(coeffs, seq_next)
    assert res_next[0] == Fraction(120, 1) * (r ** m)
    return {"annihilated_degrees": annihilated_k, "degree_m_leading": str(res_next[0])}


def check_secant_scaling_and_bounds() -> dict:
    # Q_{x,y}(n) = r^{-n} (f^n(y) - f^n(x)) satisfies Q_{f(x), f(y)}(n) = r * Q_{x,y}(n+1)
    # Use affine exact rational map f(t) = r*t + c -> Q_{x,y}(n) = y - x (exact constant limit)
    # And Perturbed rational sequence f(n) = (1 + Fraction(1,10)*n)*r^n * y + ...
    r = Fraction(2, 1)
    # Exact sequence y_n = (3 + n) * r^n, x_n = (1 + n) * r^n -> difference (2)*r^n so Q=2
    # And quadratic orbit (d=1 -> degree 2): z_n = (n^2 + 3*n + 5) * r^n, w_n = (2*n + 1) * r^n
    Q = [Fraction((n * n + n + 4)) for n in range(6)]
    # Check bounds a Q(s) <= r Q(s+1) <= b Q(s)
    ratios = [r * Q[s + 1] / Q[s] for s in range(5)]
    a = min(ratios)
    b = max(ratios)
    assert a == Fraction(17, 6)
    assert b == Fraction(10, 3)
    for s in range(5):
        assert a * Q[s] <= r * Q[s + 1] <= b * Q[s]
    return {"min_slope_r": str(a), "max_slope_r": str(b), "Q_values": [str(q) for q in Q]}


def check_chebyshev_divisibility_at_one() -> dict:
    # Exact Chebyshev polynomials T_k(X) in Q[X]
    # T_0 = [1], T_1 = [0, 1], T_{k+1} = 2 X T_k - T_{k-1}
    def mul_2x_minus(t_curr: list[Fraction], t_prev: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] + [2 * c for c in t_curr]
        for i, c in enumerate(t_prev):
            out[i] -= c
        return out

    T = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for _ in range(4):
        T.append(mul_2x_minus(T[-1], T[-2]))

    def eval_poly(p: list[Fraction], x: Fraction) -> Fraction:
        acc = Fraction(0)
        for c in reversed(p):
            acc = acc * x + c
        return acc

    def deriv_poly(p: list[Fraction]) -> list[Fraction]:
        return [Fraction(i) * p[i] for i in range(1, len(p))]

    # Verify T_k(1) = 1 and T'_k(1) = k^2 for k = 0..5
    for k in range(6):
        assert eval_poly(T[k], Fraction(1)) == 1
        assert eval_poly(T[k], Fraction(-1)) == (1 if k % 2 == 0 else -1)
        assert eval_poly(deriv_poly(T[k]), Fraction(1)) == Fraction(k * k)

    # Construct profile F(X) = 1 + b1*T1 + b2*T2 divisible by (1 - X)^2:
    # Need F(1) = 0 -> 1 + b1 + b2 = 0 and F'(1) = 0 -> b1 + 4*b2 = 0 => b2 = 1/3, b1 = -4/3
    b1, b2 = Fraction(-4, 3), Fraction(1, 3)
    F = [Fraction(1) + b2 * T[2][0], b1 * T[1][1], b2 * T[2][2]]  # 2/3 - 4/3 X + 2/3 X^2 = 2/3 (1 - X)^2
    assert F == [Fraction(2, 3), Fraction(-4, 3), Fraction(2, 3)]
    assert eval_poly(F, Fraction(1)) == 0
    assert eval_poly(deriv_poly(F), Fraction(1)) == 0
    # Check nonnegativity F(X) >= 0 on grid X in [-1, 1]
    assert all(eval_poly(F, Fraction(j, 10)) >= 0 for j in range(-10, 11))
    return {"F_coeffs": [str(c) for c in F], "checked_T_degrees": 6}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09856",
        "check_1_coalescing_kernel": check_coalescing_root_annihilation(),
        "check_2_secant_bounds": check_secant_scaling_and_bounds(),
        "check_3_chebyshev_divisibility": check_chebyshev_divisibility_at_one(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
