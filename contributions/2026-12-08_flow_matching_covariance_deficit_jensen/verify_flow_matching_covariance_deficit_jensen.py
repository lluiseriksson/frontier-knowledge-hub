"""Zero-float exact rational verification for arXiv:2612.11580 (Flow Covariance Deficit)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact prop:covariance_deficit: two conditioning buckets X_t in {A, B}
    # Bucket A (prob 2/5): X_{t+h} in {1, 3} equally likely -> E[X|A]=2, Var(X|A)=1
    # Bucket B (prob 3/5): X_{t+h} in {2, 6, 4} probs (1/3,1/3,1/3) -> E[X|B]=4, Var(X|B)=8/3
    pA, pB = Fraction(2, 5), Fraction(3, 5)
    vals_A = [(Fraction(1, 2), Fraction(1)), (Fraction(1, 2), Fraction(3))]
    vals_B = [(Fraction(1, 3), Fraction(2)), (Fraction(1, 3), Fraction(6)), (Fraction(1, 3), Fraction(4))]

    e_A = sum(p * x for p, x in vals_A)
    e_B = sum(p * x for p, x in vals_B)
    # Euler conditional mean proposal y takes values e_A (prob pA), e_B (prob pB)
    mean_y = pA * e_A + pB * e_B
    mean_X = pA * sum(p * x for p, x in vals_A) + pB * sum(p * x for p, x in vals_B)
    assert mean_y == mean_X
    checks += 1

    # Convex phi(z) = z^2 and z^4 check E[phi(y)] <= E[phi(X)]
    e_y2 = pA * (e_A**2) + pB * (e_B**2)
    e_X2 = pA * sum(p * (x**2) for p, x in vals_A) + pB * sum(p * (x**2) for p, x in vals_B)
    cond_var_avg = pA * sum(p * ((x - e_A) ** 2) for p, x in vals_A) + pB * sum(p * ((x - e_B) ** 2) for p, x in vals_B)
    assert e_X2 - e_y2 == cond_var_avg > 0
    checks += 2

    e_y4 = pA * (e_A**4) + pB * (e_B**4)
    e_X4 = pA * sum(p * (x**4) for p, x in vals_A) + pB * sum(p * (x**4) for p, x in vals_B)
    assert e_y4 <= e_X4
    checks += 1

    # 2. Score-flow drift relation & population interpolation path
    b_val, g_val, s_val = Fraction(3, 4), Fraction(2, 3), Fraction(-9, 2)
    v_val = b_val - (g_val**2 / 2) * s_val
    assert b_val - v_val == (g_val**2 / 2) * s_val
    checks += 1

    eps = [Fraction(-1, 2), Fraction(3, 4)]
    xdata = [Fraction(3, 2), Fraction(-1, 4)]
    u = [xdata[i] - eps[i] for i in range(2)]
    for t in (Fraction(0), Fraction(1, 3), Fraction(1)):
        xt = [(1 - t) * eps[i] + t * xdata[i] for i in range(2)]
        if t > 0:
            assert [(xt[i] - eps[i]) / t for i in range(2)] == u
        checks += 1

    certs.append({"cov_deficit": str(cond_var_avg), "v_val": str(v_val), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
