"""Exact-Q verifier for Fourier Bochner PSD kernel & Maximum Mean Discrepancy (MMD) quadratic form (arXiv:2612.02715)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Bochner Fourier kernel k(x, y) = cos(x - y) = c(x)c(y) + s(x)s(y) on rational Pythagorean points:
    # (c_i, s_i) on unit circle: (1,0), (3/5, 4/5), (5/13, 12/13), (-4/5, 3/5)
    pts = [
        (Fraction(1), Fraction(0)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(-4, 5), Fraction(3, 5)),
    ]
    K = [[pts[i][0] * pts[j][0] + pts[i][1] * pts[j][1] for j in range(4)] for i in range(4)]

    # 2. Signed measure difference w = P - Q (sum w_i = 0): MMD^2(P, Q) = w^T K w == (sum w_i c_i)^2 + (sum w_i s_i)^2 >= 0
    ws = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2)],
        [Fraction(1), Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(1, 3), Fraction(2, 3), Fraction(-1, 4), Fraction(-3, 4)],
    ]
    mmd_ok = True
    for w in ws:
        quad = sum(w[i] * K[i][j] * w[j] for i in range(4) for j in range(4))
        fc = sum(w[i] * pts[i][0] for i in range(4))
        fs = sum(w[i] * pts[i][1] for i in range(4))
        if quad != fc * fc + fs * fs or quad < 0:
            mmd_ok = False
    ok &= mmd_ok
    lines.append(f"bochner_fourier_mmd_quadratic_form_3measures={mmd_ok}")

    # 3. RKHS Integral Control |E_P[f] - E_Q[f]|^2 <= ||f||_H^2 * MMD^2(P, Q) for f(x) = a*c(x) + b*s(x)
    a, b = Fraction(2), Fraction(-3)
    f_norm_sq = a * a + b * b  # 13
    w = ws[0]
    int_diff = sum(w[i] * (a * pts[i][0] + b * pts[i][1]) for i in range(4))
    fc = sum(w[i] * pts[i][0] for i in range(4))
    fs = sum(w[i] * pts[i][1] for i in range(4))
    mmd_sq = fc * fc + fs * fs
    ctrl_ok = (int_diff * int_diff <= f_norm_sq * mmd_sq and
               f_norm_sq * mmd_sq - int_diff * int_diff == (a * fs - b * fc) ** 2)
    ok &= ctrl_ok
    lines.append(f"rkhs_integral_control_bound: diff^2={int_diff**2} <= ||f||^2*MMD^2={f_norm_sq*mmd_sq} ok={ctrl_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
