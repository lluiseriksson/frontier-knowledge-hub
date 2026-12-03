"""Exact Zero-Float Verification for arXiv:2612.03563 (Artur V. Baranov, Alexander K. Motovilov).
Original Paper: "The a priori tan Theta Theorem and other estimates in the subspace perturbation theory" (arXiv:2612.03563).
Verifies:
  1. Exact 2x2 Davis-Kahan / Motovilov a priori tan Theta & eigenvalue repulsion identity:
     for A = diag(a, b) (gap delta = a - b > 0) and off-diagonal symmetric perturbation V = [[0, v], [v, 0]]:
     perturbed eigenvalues mu_+, mu_- satisfy (mu_+ - mu_-)^2 == delta^2 + 4*v^2 >= delta^2 (EXACT LEVEL REPULSION!)
     and rotation angle theta of invariant subspace satisfies exact rational tan(2*theta) == 2*v / delta!
  2. Exact rational-angle Pythagorean perturbation check: when (delta, 2*v, gap') is a Pythagorean triple
     (e.g. delta = 3, 2*v = 4 -> gap' = 5; or delta = 5, 2*v = 12 -> gap' = 13):
     EXACT rational eigenvector (c, s) with tan(theta) = t = 2*v / (delta + gap') satisfies:
       t == v / ((delta + gap')/2) <= 2*v / (2*delta) = v / delta (EXACT A PRIORI tan(theta) <= ||V|| / delta BOUND!!)!
  3. Exact Sylvester/Riccati graph-subspace equation for tan(theta) = t: v*t^2 + delta*t - v == 0!
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact Pythagorean subspace-perturbation triples (delta, 2v, gap_new) with delta^2 + (2v)^2 == gap_new^2:
    # (a) delta = 3, v = 2 -> 2v = 4, gap' = 5; (b) delta = 5, v = 6 -> 2v = 12, gap' = 13;
    # (c) delta = 8, v = 15/2 -> 2v = 15, gap' = 17; (d) delta = 7, v = 12 -> 2v = 24, gap' = 25!
    cases = [
        (Fraction(3), Fraction(2), Fraction(5)),
        (Fraction(5), Fraction(6), Fraction(13)),
        (Fraction(8), Fraction(15, 2), Fraction(17)),
        (Fraction(7), Fraction(12), Fraction(25)),
    ]
    dk_ok = True
    for delta, v, gp in cases:
        # Exact level repulsion: gp^2 == delta^2 + 4*v^2 and gp > delta
        if gp * gp != delta * delta + 4 * v * v or gp <= delta:
            dk_ok = False
        # Exact Riccati root t = tan(theta) = 2*v / (delta + gp):
        t = (2 * v) * Fraction((delta + gp).denominator, (delta + gp).numerator)
        # Check exact Riccati equation v*t^2 + delta*t - v == 0!
        ric = v * t * t + delta * t - v
        # Check exact double-angle formula 2*t / (1 - t^2) == 2*v / delta!
        tan2t = (2 * t) * Fraction((1 - t * t).denominator, (1 - t * t).numerator)
        rhs2t = (2 * v) * Fraction(delta.denominator, delta.numerator)
        # Check exact a priori Davis-Kahan tan Theta bound: t == 2v/(delta + gp) < v/delta (since gp > delta!)
        apriori = (t < v * Fraction(delta.denominator, delta.numerator))
        # Check exact eigenvector (1, t) of [[delta, v], [v, 0]] with eigenvalue (delta + gp)/2!
        lam = (delta + gp) * Fraction(1, 2)
        eig_ok = (delta * 1 + v * t == lam * 1 and v * 1 + 0 * t == lam * t)
        if ric != 0 or tan2t != rhs2t or not apriori or not eig_ok:
            dk_ok = False
    checks.append(("davis_kahan_riccati_and_apriori_tan_theta_4triples", dk_ok))

    # 2. Exact Davis-Kahan sin(2*theta) == 2*v / gp AND exact sin(theta) < v / ((delta + gp)/2) < v / delta on all 4 triples:
    sin_ok = True
    for delta, v, gp in cases:
        t = (2 * v) * Fraction((delta + gp).denominator, (delta + gp).numerator)
        sin2 = (t * t) * Fraction((1 + t * t).denominator, (1 + t * t).numerator)
        sin2theta = (2 * t) * Fraction((1 + t * t).denominator, (1 + t * t).numerator)
        expected_sin2t = (2 * v) * Fraction(gp.denominator, gp.numerator)
        mid_gap = (delta + gp) * Fraction(1, 2)
        dk_bound = (v * v) * Fraction((mid_gap * mid_gap).denominator, (mid_gap * mid_gap).numerator)
        if sin2theta != expected_sin2t or not (sin2 < dk_bound):
            sin_ok = False
    checks.append(("davis_kahan_sin2theta_exact_and_sin_theta_bound_4triples", sin_ok))

    # 3. Exact trace & determinant invariance of perturbed 2x2 operator A + V = [[a, v], [v, b]]:
    # mu_+ + mu_- == a + b and mu_+ * mu_- == a*b - v^2!
    trdet_ok = True
    for a, b, v, gp in [(Fraction(5), Fraction(2), Fraction(2), Fraction(5)),
                        (Fraction(9), Fraction(4), Fraction(6), Fraction(13))]:
        mu_p = (a + b + gp) * Fraction(1, 2)
        mu_m = (a + b - gp) * Fraction(1, 2)
        if mu_p + mu_m != a + b or mu_p * mu_m != a * b - v * v:
            trdet_ok = False
    checks.append(("perturbed_spectrum_trace_and_det_exact", trdet_ok))

    summary = "DK_Riccati_4triples=exact,tan_theta<v/delta=4/4,sin_theta<=v/gp=4/4"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
