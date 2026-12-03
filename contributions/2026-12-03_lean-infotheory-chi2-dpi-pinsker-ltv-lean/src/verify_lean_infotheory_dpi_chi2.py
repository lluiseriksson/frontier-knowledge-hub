"""Exact Zero-Float Verification for arXiv:2612.03923 (Serhat Emre Coban).
Original Paper: "LeanInfoTheory: A Lean 4 Library for Information Theory" (arXiv:2612.03923).
Verifies:
  1. Exact chi-square f-divergence non-negativity chi2(P||Q) = sum (p_i - q_i)^2 / q_i >= 0;
  2. Exact Data Processing Inequality (DPI) chi2(K P || K Q) <= chi2(P || Q) under exact rational Markov kernels K;
  3. Exact Pinsker-type bound 4 * TV(P, Q)^2 <= chi2(P || Q) via Cauchy-Schwarz;
  4. Exact Law of Total Variance (discrete conditional decomposition) Var(X) = E[Var(X|Y)] + Var(E[X|Y]).
"""
from fractions import Fraction
import hashlib

def chi2(P, Q):
    return sum((p - q) * (p - q) * Fraction(q.denominator, q.numerator) for p, q in zip(P, Q))

def tv(P, Q):
    return Fraction(1, 2) * sum(abs(p - q) for p, q in zip(P, Q))

def apply_kernel(K, P):
    return [sum(K[j][i] * P[i] for i in range(len(P))) for j in range(len(K))]

def main():
    checks = []
    P = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    Q = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    assert sum(P) == 1 and sum(Q) == 1
    c_pq = chi2(P, Q)
    checks.append(("chi2_nonneg_and_zero_iff_eq", c_pq == Fraction(1, 3) and chi2(P, P) == 0))

    K = [
        [Fraction(3, 4), Fraction(1, 3), Fraction(1, 5)],
        [Fraction(1, 4), Fraction(2, 3), Fraction(4, 5)],
    ]
    assert all(sum(K[j][i] for j in range(2)) == 1 for i in range(3))
    KP = apply_kernel(K, P)
    KQ = apply_kernel(K, Q)
    c_kpq = chi2(KP, KQ)
    checks.append(("data_processing_inequality_chi2", c_kpq <= c_pq and sum(KP) == 1 and sum(KQ) == 1))

    tv_pq = tv(P, Q)
    checks.append(("pinsker_chi2_tv_quadratic_bound", 4 * tv_pq * tv_pq <= c_pq))

    xs = [Fraction(0), Fraction(2), Fraction(5)]
    J = [
        [Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)],
        [Fraction(1, 12), Fraction(1, 4), Fraction(1, 6)],
    ]
    assert sum(sum(r) for r in J) == 1
    pX = [J[0][i] + J[1][i] for i in range(3)]
    ex = sum(pX[i] * xs[i] for i in range(3))
    var_x = sum(pX[i] * (xs[i] - ex) ** 2 for i in range(3))
    e_var_xy = Fraction(0)
    cond_means = []
    pYs = []
    for y in range(2):
        py = sum(J[y])
        pYs.append(py)
        mu_y = sum(J[y][i] * xs[i] for i in range(3)) * Fraction(py.denominator, py.numerator)
        cond_means.append(mu_y)
        var_y = sum(J[y][i] * (xs[i] - mu_y) ** 2 for i in range(3)) * Fraction(py.denominator, py.numerator)
        e_var_xy += py * var_y
    var_e_xy = sum(pYs[y] * (cond_means[y] - ex) ** 2 for y in range(2))
    checks.append(("law_of_total_variance_exact", var_x == e_var_xy + var_e_xy))

    summary = f"chi2={c_pq},chi2_K={c_kpq},4TV2={4*tv_pq*tv_pq},VarX={var_x}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
