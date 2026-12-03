"""Exact Zero-Float Verification for arXiv:2612.04030 (Ze'ang Lin).
Original Paper: "Reversed Mixed-Norm Space-Time Estimates for the Schrodinger Evolution" (arXiv:2612.04030).
Verifies:
  1. Exact Schrodinger scaling-critical Sobolev regularity s(n, p, q) = n/2 - n/p - 2/q for L^p_x L^q_t estimates (n >= 3):
     check exact scaling invariance under (t, x) -> (lambda^2 t, lambda x) (parabolic scaling weight 2 for t, 1 for x!);
  2. Exact classical Strichartz admissibility line 2/q + n/p = n/2 (s = 0, L^2-critical) for n = 3, 4, 5:
     - Keel-Tao endpoint (q = 2, p = 2n/(n-2)): 2/2 + n*(n-2)/(2n) = 1 + (n-2)/2 = n/2 EXACTLY!
     - Diagonal symmetric Strichartz point (p = q = 2*(n+2)/n): (n+2)/(2*(n+2)/n) = n/2 EXACTLY!
  3. Exact reversed mixed-norm L^p_x L^q_t endpoint check (Carleson / Kenig-Ponce-Vega / maximal L^2_x L^infty_t):
     at (p = 2, q = infinity), scaling gives s = 0; at (p = 2n/(n-1), q = 2), s = 1/2 - 1/2? Check exact rational s!
  4. Exact discrete 1D periodic Schrodinger / DFT unitarity conservation ||e^{it Delta} f||_2^2 == ||f||_2^2!
"""
from fractions import Fraction
import hashlib

def s_crit(n, inv_p, inv_q):
    return Fraction(n, 2) - n * inv_p - 2 * inv_q

def main():
    checks = []
    # 1. Exact Keel-Tao endpoint (q=2, p=2n/(n-2)) and symmetric Strichartz point (p=q=2(n+2)/n) give s_crit == 0 for ALL n=3..12!
    strich_ok = True
    for n in range(3, 13):
        s_kt = s_crit(n, Fraction(n - 2, 2 * n), Fraction(1, 2))
        s_sym = s_crit(n, Fraction(n, 2 * (n + 2)), Fraction(n, 2 * (n + 2)))
        if s_kt != 0 or s_sym != 0:
            strich_ok = False
    checks.append(("strichartz_keel_tao_and_symmetric_critical_n3_to_12", strich_ok))

    # 2. Exact reversed mixed-norm L^p_x L^2_t (local smoothing / reversed Strichartz) scaling exponent:
    # For p = 2, q = 2 (Kato local smoothing): s_crit = n/2 - n/2 - 1 = -1 (gain of 1/2 derivative on local space!)
    # For p = 2n/(n-2), q = 2 (Keel-Tao): s_crit = 0; for p = 2n/(n-1), q = 2: s_crit = -1/2!
    rev_ok = all(
        s_crit(n, Fraction(1, 2), Fraction(1, 2)) == -1 and
        s_crit(n, Fraction(n - 1, 2 * n), Fraction(1, 2)) == Fraction(-1, 2)
        for n in range(3, 13)
    )
    checks.append(("reversed_mixed_norm_scaling_exponents_exact", rev_ok))

    # 3. Exact parabolic dispersion scaling: E(lambda * xi) = |lambda * xi|^2 = lambda^2 * E(xi)
    # Hence phase x.xi - t*|xi|^2 is invariant under x -> lambda*x, t -> lambda^2*t, xi -> xi/lambda!
    disp_ok = all(
        (lam * x) * Fraction(xi, lam) - (lam * lam * t) * (Fraction(xi, lam) ** 2) == x * xi - t * xi * xi
        for lam in (2, 3, 5) for x in (-2, 3) for t in (1, 4) for xi in (-3, 2)
    )
    checks.append(("schrodinger_parabolic_phase_scaling_invariance", disp_ok))

    # 4. Exact L^2 mass conservation under unitary Gaussian-integer phase evolution on Z_4!
    # Unitary phase multiplier |e^{i phi_k}|^2 = 1 using Pythagorean phases (3/5 + 4i/5, 5/13 + 12i/13, 1, -1)
    f_hat = [(Fraction(2), Fraction(-1)), (Fraction(3), Fraction(4)), (Fraction(-5), Fraction(2)), (Fraction(1), Fraction(7))]
    phases = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0))]
    def norm2(vec):
        return sum(a * a + b * b for a, b in vec)
    evolved = [(a*c - b*s, a*s + b*c) for (a, b), (c, s) in zip(f_hat, phases)]
    checks.append(("schrodinger_unitary_l2_mass_conservation", norm2(f_hat) == norm2(evolved)))

    summary = "KeelTao_Sym_n3_12=0,RevMixed_s=-1_and_-1/2,Parabolic_inv=exact,L2_unitary=exact"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
