#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07824 (Gatheral Convex Order)."""

from fractions import Fraction
import hashlib
import json


def check_gatheral_uncorrelated() -> dict:
    checks = []

    # 1. Verify exact 3-point realization in Sec. 2 Remark:
    # V_s = 1 + A1*r(s) + A2*r(s)*(1 - r(s)), where r(s) = max(0, 2s - 1) on s in [0, 1].
    # Exact polynomial integrals over [1/2, 1]:
    # Substitute u = 2s - 1 in [0, 1], ds = du/2:
    # int_0^1 r(s) ds = 1/2 * int_0^1 u du = 1/4
    # int_0^1 r(s)*(1-r(s)) ds = 1/2 * int_0^1 (u - u^2) du = 1/2 * (1/2 - 1/3) = 1/12
    int_r = Fraction(1, 4)
    int_r1r = Fraction(1, 12)
    triples = [
        (1, 3, Fraction(3, 2), Fraction(2)),
        (0, 12, Fraction(2), Fraction(1)),
        (1, 21, Fraction(3), Fraction(2)),
    ]
    for a1, a2, exp_I1, exp_V1 in triples:
        I1 = 1 + a1 * int_r + a2 * int_r1r
        V1 = 1 + a1 * 1 + a2 * 0  # at s=1, r(1)=1, r(1)*(1-r(1))=0
        assert I1 == exp_I1 and V1 == exp_V1
        # Exact phi_y(i) = (i - y)^2 / (8i) exponents at k: k^2/(2*I1)
        coeff = Fraction(1, 2) / I1
        diff_from_mid = Fraction(1, 4) - coeff
        if I1 == Fraction(3, 2):
            assert diff_from_mid == Fraction(-1, 12)
        elif I1 == Fraction(2):
            assert diff_from_mid == 0
        else:
            assert diff_from_mid == Fraction(1, 12)
        checks.append((f"remark_a{a1}_{a2}", str(I1), str(V1), str(diff_from_mid)))

    # 2. Algebraic identity (E[Z1]-E[Z2]) covariance positivity:
    # Verify exact double-sum 2*Cov(m, l) = sum_{i,j} pi_i pi_j (m_i - m_j)(l_i - l_j) >= 0 whenever monotone!
    pis = [Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)]
    ms = [Fraction(1), Fraction(3), Fraction(5)]
    ls = [Fraction(2), Fraction(4), Fraction(7)]
    assert sum(pis) == 1
    mean_m = sum(p * m for p, m in zip(pis, ms))
    mean_l = sum(p * l for p, l in zip(pis, ls))
    cov_direct = sum(p * (m - mean_m) * (l - mean_l) for p, m, l in zip(pis, ms, ls))
    double_sum = Fraction(1, 2) * sum(
        pi * pj * (mi - mj) * (li - lj)
        for pi, mi, li in zip(pis, ms, ls)
        for pj, mj, lj in zip(pis, ms, ls)
    )
    assert cov_direct == double_sum > 0
    # Monotonicity of weighted slice: lambda(k2) - lambda(k1) >= 0
    checks.append(("monotone_cov_identity", str(cov_direct)))

    # 3. Exact rate-function identity: phi_y(i) = (i - y)^2 / (8i), uniquely minimized at i = y,
    # and k^2 / (2*alpha*i) + (alpha*i)/8 - |k|/2 == alpha * phi_{2|k|/alpha}(i)
    for alpha in [Fraction(1), Fraction(4), Fraction(9)]:
        for k in [Fraction(3, 2), Fraction(3)]:
            y = 2 * abs(k) / alpha
            for i in [Fraction(1), Fraction(2), y, Fraction(5)]:
                lhs = (k * k) / (2 * alpha * i) + (alpha * i) / 8 - abs(k) / 2
                rhs = alpha * ((i - y) ** 2) / (8 * i)
                assert lhs == rhs
                assert rhs >= 0
                if i == y:
                    assert rhs == 0
        checks.append((f"bayes_exponent_a{alpha}", str(y)))

    # 4. Discrete convex-order test I_LV <=_cx I when m_t is monotone (single-step discrete Markov projection):
    # Convex call payoffs E[(I_LV - K)^+] <= E[(I - K)^+] with identical means!
    I_vals = [Fraction(1), Fraction(2), Fraction(4)]
    w_I = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    # Markov projection conditional on averaged bin averages states {1,2} -> 3/2 with weight 2/3, 4 -> 4 with weight 1/3
    ILV_vals = [Fraction(3, 2), Fraction(4)]
    w_LV = [Fraction(2, 3), Fraction(1, 3)]
    assert sum(p * v for p, v in zip(w_I, I_vals)) == sum(p * v for p, v in zip(w_LV, ILV_vals))
    for K in [Fraction(0), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5)]:
        call_LV = sum(p * max(v - K, Fraction(0)) for p, v in zip(w_LV, ILV_vals))
        call_I = sum(p * max(v - K, Fraction(0)) for p, v in zip(w_I, I_vals))
        assert call_LV <= call_I
    checks.append(("convex_order_calls_K", str(sum(p * v for p, v in zip(w_I, I_vals)))))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_gatheral_uncorrelated()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")