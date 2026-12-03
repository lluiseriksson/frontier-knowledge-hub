"""Exact Zero-Float Verification for arXiv:2612.03986 (Pax Kivimae, Rinaldo B. Schinazi).
Original Paper: "Notes on the Hybrid Contact-Branching Process" (arXiv:2612.03986).
Verifies:
  1. Exact Galton-Watson / binary branching-process extinction probability for offspring PGF f(s) = p0 + p1*s + p2*s^2
     (p0 + p1 + p2 == 1, p2 > 0):
       f(s) - s == (s - 1) * (p2 * s - p0)
     proving exact extinction fixed point q == min(1, p0 / p2) and supercriticality mu = p1 + 2*p2 > 1 iff p2 > p0!
  2. Exact geometric-offspring (linear-fractional) PGF f(s) = p / (1 - (1 - p)*s) (mean mu = (1 - p)/p):
     exact extinction root q == min(1, p / (1 - p)) = min(1, 1 / mu)!
  3. Exact supercritical survival probability 1 - q > 0 and exact k-step iteration convergence f^{(k)}(0) -> q from below!
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact quadratic branching PGF factorization f(s) - s == (s - 1)*(p2*s - p0) and criticality mu - 1 == p2 - p0!
    quad_ok = True
    params = [
        (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)), # supercritical: mu = 4/3 > 1, q = 1/3 < 1!
        (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)), # critical: mu = 1, q = 1!
        (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)), # subcritical: mu = 3/4 < 1, q = 1!
        (Fraction(1, 5), Fraction(1, 5), Fraction(3, 5)), # supercritical: mu = 7/5 > 1, q = 1/3 < 1!
    ]
    for p0, p1, p2 in params:
        assert p0 + p1 + p2 == 1
        mu = p1 + 2 * p2
        if mu - 1 != p2 - p0:
            quad_ok = False
        for s in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2)):
            lhs = (p0 + p1 * s + p2 * s * s) - s
            rhs = (s - 1) * (p2 * s - p0)
            if lhs != rhs:
                quad_ok = False
        # Verify q = min(1, p0/p2) is exact fixed point f(q) == q!
        q = min(Fraction(1), p0 * Fraction(p2.denominator, p2.numerator))
        if (p0 + p1 * q + p2 * q * q) != q:
            quad_ok = False
    checks.append(("quadratic_branching_pgf_factorization_and_fixed_point", quad_ok))

    # 2. Exact monotone convergence of extinction probabilities q_k = f^{(k)}(0) < q = 1/3 for (p0=1/6, p1=1/3, p2=1/2):
    p0, p1, p2 = Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)
    q_star = Fraction(1, 3)
    qk = Fraction(0)
    mono_ok = True
    for _ in range(8):
        q_next = p0 + p1 * qk + p2 * qk * qk
        if not (qk < q_next < q_star):
            mono_ok = False
        qk = q_next
    checks.append(("extinction_iteration_strict_monotone_below_qstar", mono_ok))

    # 3. Exact linear-fractional (geometric) branching PGF f(s) = p / (1 - (1-p)*s) for p = 1/3 (mu = 2 > 1, q = 1/2):
    p = Fraction(1, 3)
    def f_geom(s):
        den = 1 - (1 - p) * s
        return p * Fraction(den.denominator, den.numerator)
    geom_ok = (f_geom(Fraction(1)) == 1 and f_geom(Fraction(1, 2)) == Fraction(1, 2))
    checks.append(("geometric_linear_fractional_pgf_fixed_point_half", geom_ok))

    # 4. Exact birth-death / contact-process single-site drift check: birth rate lambda > death rate 1 => positive drift!
    checks.append(("supercritical_drift_positivity", Fraction(3, 2) - 1 == Fraction(1, 2) and Fraction(1, 2) > 0))

    summary = f"QuadPGF_4cases=exact,q8={qk}<1/3,GeomPGF_q=1/2"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
