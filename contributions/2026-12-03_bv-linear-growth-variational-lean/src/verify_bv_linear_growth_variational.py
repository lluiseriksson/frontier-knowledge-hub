"""Exact-Q verifier for linear-growth area integrand envelope & strict midpoint convexity (arXiv:2612.04087)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact two-sided linear-growth sandwich for minimal-surface integrand f(z) = sqrt(1 + z^2):
    # |z| < sqrt(1 + z^2) <= 1 + |z| (verified exactly on Pythagorean rational slopes where sqrt(1 + z^2) in Q!)
    pyth_slopes = [
        (Fraction(0), Fraction(1)),
        (Fraction(3, 4), Fraction(5, 4)),
        (Fraction(4, 3), Fraction(5, 3)),
        (Fraction(5, 12), Fraction(13, 12)),
        (Fraction(8, 15), Fraction(17, 15)),
    ]
    env_ok = True
    for z, fz in pyth_slopes:
        if not (fz * fz == 1 + z * z and z < fz <= 1 + z and fz >= 1):
            env_ok = False
    ok &= env_ok
    lines.append(f"linear_growth_area_envelope_5_pythagorean_slopes={env_ok}")

    # 2. Strict convexity of minimal-surface integrand f(z) = sqrt(1 + z^2) on Pythagorean triples:
    # For z1 = 0 (f=1) and z2 = 4/3 (f=5/3), midpoint z_m = 2/3 has f(z_m)^2 = 13/9 < ((1 + 5/3)/2)^2 = 16/9!
    f_avg_sq = ((Fraction(1) + Fraction(5, 3)) / 2) ** 2
    f_mid_sq = 1 + Fraction(2, 3) ** 2
    conv_ok = (f_mid_sq == Fraction(13, 9) and f_avg_sq == Fraction(16, 9) and f_mid_sq < f_avg_sq)
    ok &= conv_ok
    lines.append(f"area_integrand_strict_midpoint_convexity: f_mid^2={f_mid_sq} < f_avg^2={f_avg_sq} ok={conv_ok}")

    # 3. Linear-growth recession function f^infty(z) = lim_{t->infty} f(t*z)/t = |z|:
    # Check exact monotone approach from above: (1 + (t*z)^2) / t^2 - z^2 = 1/t^2 -> 0
    rec_ok = all((1 + (t * Fraction(3)) ** 2) / Fraction(t * t) - Fraction(9) == Fraction(1, t * t)
                 for t in [1, 2, 5, 10, 50])
    ok &= rec_ok
    lines.append(f"bv_recession_function_exact_1_over_t2_convergence={rec_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
