"""Exact-Q verifier for arXiv:2612.07832 (Hektor et al., 3WM KI-TWPA).

Zero-float pure stdlib verification over Q and Q[i] using fractions.Fraction and hashlib.
"""

from fractions import Fraction
import hashlib
import json


class Qi:
    """Exact Gaussian rational a + b*i over fractions.Fraction."""

    def __init__(self, re, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return Qi(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        o = o if isinstance(o, Qi) else Qi(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


def mm2(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def tr2(A):
    return A[0][0] + A[1][1]


def mpow2(A, k):
    res = [[Qi(1), Qi(0)], [Qi(0), Qi(1)]]
    for _ in range(k):
        res = mm2(res, A)
    return res


def cell_abcd(omega, L, C, Lf):
    """Exact Eq. (Tcell) + Eq. (Yfinger) over Q[i]."""
    S = [[Qi(1), Qi(0, omega * L)], [Qi(0), Qi(1)]]
    den = Fraction(2) - omega * omega * Lf * C
    if den == 0:
        raise ZeroDivisionError("Finger stub series resonance pole")
    Y_imag = (Fraction(2) * omega * C) / den
    P = [[Qi(1), Qi(0)], [Qi(0, Y_imag), Qi(1)]]
    return mm2(S, P), Y_imag


def run_checks():
    checks = []

    def check(name, cond, detail):
        if not cond:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append({"name": name, "ok": True, "detail": str(detail)})

    # 1. Exact Q[i] ABCD unimodularity, pure-real trace, and Bragg vs stub cutoffs
    # Scaled rational parameters matching unloaded (u) & loaded (l) cell ratios
    Lu, Cu, Lfu = Fraction(15), Fraction(6), Fraction(280)
    Ll, Cl, Lfl = Fraction(15), Fraction(2), Fraction(95)

    for tag, (L, C, Lf) in [("unloaded", (Lu, Cu, Lfu)), ("loaded", (Ll, Cl, Lfl))]:
        bragg_w2 = Fraction(4) / ((L + 2 * Lf) * C)
        stub_w2 = Fraction(2) / (Lf * C)
        check(f"{tag}_bragg_strictly_below_stub", bragg_w2 < stub_w2, (bragg_w2, stub_w2))

        for w_num in [Fraction(1, 50), Fraction(1, 30), Fraction(1, 20), Fraction(1, 10)]:
            T, _ = cell_abcd(w_num, L, C, Lf)
            check(f"{tag}_cell_det_eq_1_w={w_num}", det2(T) == Qi(1), det2(T))
            tr = tr2(T)
            expected_tr = Fraction(2) - (Fraction(2) * w_num * w_num * L * C) / (Fraction(2) - w_num * w_num * Lf * C)
            check(f"{tag}_cell_trace_pure_real_w={w_num}", tr == Qi(expected_tr, 0), tr)
            in_pass = (w_num * w_num <= bragg_w2)
            trace_in_band = (Fraction(-2) <= tr.re <= Fraction(2))
            check(f"{tag}_bragg_iff_passband_w={w_num}", in_pass == trace_in_band, (in_pass, tr.re))

    # 2. Supercell T_sc = T_u^a T_l^b T_u^a unimodularity & palindromic cyclic trace invariance
    for w in [Fraction(1, 40), Fraction(1, 25), Fraction(1, 15)]:
        Tu, _ = cell_abcd(w, Lu, Cu, Lfu)
        Tl, _ = cell_abcd(w, Ll, Cl, Lfl)
        Tsc_sym = mm2(mm2(mpow2(Tu, 3), mpow2(Tl, 2)), mpow2(Tu, 3))
        Tsc_cyc = mm2(mpow2(Tu, 6), mpow2(Tl, 2))
        check(f"supercell_det_1_w={w}", det2(Tsc_sym) == Qi(1), det2(Tsc_sym))
        check(f"supercell_cyclic_trace_invariance_w={w}", tr2(Tsc_sym) == tr2(Tsc_cyc), tr2(Tsc_sym))
        check(f"supercell_trace_pure_real_w={w}", tr2(Tsc_sym).im == 0, tr2(Tsc_sym))

    # 3. Linear delay cancellation in Bloch phase-matching (eq:bloch_degenerate)
    for T0, Kp, Kh in [(Fraction(17, 100), Fraction(11, 5), Fraction(11, 10)), (Fraction(3, 8), Fraction(7, 4), Fraction(7, 8))]:
        wp = Fraction(11)
        Kstar_p = Kp - wp * T0
        Kstar_h = Kh - (wp / 2) * T0
        check(f"linear_delay_cancels_T0={T0}", (Kstar_p - 2 * Kstar_h) == (Kp - 2 * Kh), Kstar_p - 2 * Kstar_h)

    # 4. Receiver-scale invariance of N_sys & added noise N_add formula (eq:nsys, eq:nadd)
    Pin = Fraction(1, 10**15)
    hwB = Fraction(1, 5 * 10**16)
    b_on_re, b_on_im = Fraction(7, 2), Fraction(-3, 4)
    sigma_on2 = Fraction(2, 5)
    M = 1000
    P_noise = Fraction(9, 10)
    P_tone = b_on_re ** 2 + b_on_im ** 2 - sigma_on2 / M
    for kappa in [Fraction(1), Fraction(7, 3), Fraction(1024)]:
        N_base = (Pin / hwB) * (P_noise / P_tone)
        N_scaled = (Pin / hwB) * ((kappa * kappa * P_noise) / (kappa * kappa * P_tone))
        check(f"nsys_receiver_scale_invariant_k={kappa}", N_base == N_scaled, N_base)

    # Exact rational audit of Eq. (eq:nadd) at paper benchmark values
    N_twpa = Fraction(22, 10)
    N_thr = Fraction(13)
    N_in = Fraction(1, 2) + Fraction(3, 1000)
    G_lin = Fraction(302, 10)  # 14.8 dB ~ 30.2 linear gain
    N_add = N_twpa - N_in - (N_thr - N_in) / G_lin
    check(
        "nadd_within_1p3_pm_0p1",
        Fraction(12, 10) <= N_add <= Fraction(14, 10),
        N_add,
    )
    # SNR improvement factorization: Delta_SNR = G * (sigma_thr^2 / sigma_TWPA^2)
    mu_twpa2, sig_twpa2 = Fraction(151, 5), Fraction(6, 5)
    mu_thr2, sig_thr2 = Fraction(1), Fraction(1, 6)
    G_ratio = mu_twpa2 / mu_thr2
    snr_twpa = mu_twpa2 / sig_twpa2
    snr_thr = mu_thr2 / sig_thr2
    check("delta_snr_factorization", (snr_twpa / snr_thr) == G_ratio * (sig_thr2 / sig_twpa2), snr_twpa / snr_thr)

    # 5. Quartic kinetic inductance & pump-shifted TLS critical power P_c^on(P)
    Idc = Fraction(237)
    I2s = Fraction(1514)
    I4s = Fraction(1120)
    ratio_quad = Fraction(1) + (Idc / I2s) ** 2
    ratio_quart = ratio_quad + (Idc / I4s) ** 4
    check("quartic_ki_exceeds_quadratic", ratio_quart > ratio_quad, (ratio_quad, ratio_quart))
    # Phase ratio check: (1 + 2.65%)^2 approx 1.026576 vs exact ratio_quart
    check("quartic_ki_near_1p32_percent_phase", Fraction(1024, 1000) < ratio_quart < Fraction(1030, 1000), ratio_quart)

    Pc = Fraction(1, 10**11)
    Px = Fraction(2, 10**9)
    eta = Fraction(61, 10)
    p_vals = [Fraction(0), Fraction(1, 10**11), Fraction(2, 10**9), Fraction(1, 10**7)]
    pc_on_vals = [Pc * (Fraction(1) + eta / (Fraction(1) + P / Px)) for P in p_vals]
    check(
        "pc_on_bounds_and_monotone_decay",
        pc_on_vals[0] == Pc * (1 + eta)
        and all(Pc < v <= Pc * (1 + eta) for v in pc_on_vals)
        and all(pc_on_vals[i] > pc_on_vals[i + 1] for i in range(len(pc_on_vals) - 1)),
        pc_on_vals,
    )

    payload = {
        "arxiv_id": "2612.07832",
        "check_count": len(checks),
        "checks": checks,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_checks()
