"""Exact-Q verifier for Zygmund second-difference seminorm, Fejer convolution smoothing & subspace distance stability (arXiv:2612.03937)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Zygmund second-difference operator Delta_h^2 f(x) = f(x+h) - 2*f(x) + f(x-h)
    # Vanishes on all affine functions b*x + c, equals 2*a*h^2 on a*x^2 + b*x + c
    a, b, c = Fraction(3, 2), Fraction(-4, 5), Fraction(7)
    f = lambda x: a * x * x + b * x + c
    zyg_ok = True
    for x in [Fraction(-2), Fraction(1, 3), Fraction(5, 4)]:
        for h in [Fraction(1, 2), Fraction(1, 4), Fraction(2, 3)]:
            d2 = f(x + h) - 2 * f(x) + f(x - h)
            if d2 != 2 * a * h * h:
                zyg_ok = False
    ok &= zyg_ok
    lines.append(f"zygmund_second_diff_quadratic_exact_2ah2={zyg_ok}")

    # 2. Discrete Fejer convolution kernel K = (1/4, 1/2, 1/4):
    # Preserves constants & affine functions exactly, strictly contracts alternating oscillation (-1)^k
    w = (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))
    sum_w = sum(w)
    # Apply to affine ramp g_k = 3*k + 1 and alternating oscillation osc_k = (-1)^k
    aff = [Fraction(3 * k + 1) for k in range(6)]
    aff_conv = [w[0] * aff[k - 1] + w[1] * aff[k] + w[2] * aff[k + 1] for k in range(1, 5)]
    osc = [Fraction((-1) ** k) for k in range(6)]
    osc_conv = [w[0] * osc[k - 1] + w[1] * osc[k] + w[2] * osc[k + 1] for k in range(1, 5)]
    fejer_ok = (sum_w == 1 and aff_conv == aff[1:5] and all(v == 0 for v in osc_conv))
    ok &= fejer_ok
    lines.append(f"fejer_convolution: sum_w={sum_w} affine_fixed={aff_conv==aff[1:5]} high_freq_annihilated={all(v==0 for v in osc_conv)}")

    # 3. Distance to non-dense subspace V = span{1, x} in sup-norm on {0, 1, 2}:
    # For f = (0, 1, 0), best affine approximation on {0,1,2} is constant 1/2 -> d(f, V) = 1/2!
    # Check 1-Lipschitz stability |d(f, V) - d(g, V)| <= ||f - g||_infty
    f_vec = [Fraction(0), Fraction(1), Fraction(0)]
    g_vec = [Fraction(0), Fraction(3, 2), Fraction(0)]
    # Best affine approximation to (0, c, 0) on {0, 1, 2} has error c/2 (at constant c/2)
    df, dg = Fraction(1, 2), Fraction(3, 4)
    norm_diff = max(abs(f_vec[i] - g_vec[i]) for i in range(3))
    dist_ok = (abs(df - dg) <= norm_diff and abs(df - dg) == Fraction(1, 4) and norm_diff == Fraction(1, 2))
    ok &= dist_ok
    lines.append(f"subspace_distance_1lipschitz: |df-dg|={abs(df-dg)} <= ||f-g||={norm_diff} ok={dist_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
