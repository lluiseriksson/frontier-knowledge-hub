"""
Zero-float exact verification suite for arXiv:2612.01943:
Zhiwei Liu, "Mixed moment of symmetric square and adjoint square L-functions in the
level aspect" (math.NT).

Verifies zero-float over Z and Q:
1. Section 6 Complete Quadratic Character-Kloosterman Sum (Lemmas 6.2, 6.4, Eq. (6.5)):
   - Direct exact integer evaluation via Ramanujan sums S(m^2 + a^2 + a*h, 0; c*q)
     weighted by Legendre character chi(a) = (a/q) across ALL odd primes q in {3,5,7,11,13,17,19},
     all (m, h) mod q, and coprime c in {1, 2, 3, 4, 5, 6}:
     * (m, q) = 1: S_q(m, h; q) == q * chi(-1) * (chi(h + 2m) + chi(h - 2m)) (all 3 cases!),
     * q | m:      S_q(m, h; q) == q * chi(-h) (factor-of-2 difference from Eq. (6.3)!),
     * Full factorization: S(m, h; c*q) == c*q * chi(-1) * (chi(h-2m) + chi(h+2m)) * G(h^2-4m^2; c).
2. Section 11 Exact Polynomial Transformation Eq. (11.1):
   - Exact rational verification that substituting L1 = Lam1 - X and L2 = Lam2 - 2*X*Lam1 + X^2 - Psi1/4
     into P_k(q, chi)/L(1, chi) cancels the (log q)^2 coefficient identically (1/2 - 3/4 + 1/4 = 0)
     and matches Eq. (11.1) across 64 rational parameter tuples!
3. Section 11 Hadamard Positivity & Explicit Surplus (Lemmas 11.4, 11.5, 11.7):
   - Verifies (4m + sum r_i + sum 2*a_l)^2 - 16m - sum r_i^2 - sum 2*(a_l^2 - b_l^2)
     == 2 * sum_{mu < nu} x_mu * x_nu + 2 * sum_l (a_l^2 + b_l^2) >= 0 identically
     over exact rational zero spectra (covering central zeros 2m, real Siegel zeros r_i,
     and complex conjugate pairs w_l = a_l + i*b_l)!
   - Verifies critical-strip positivity Re(1/(rho*(1-rho))) > 0 and Siegel-zero cancellation
     (1 - beta) * (1 / (beta * (1 - beta))) = 1/beta > 1 for beta in (0, 1).
4. Section 10 Parameter Optimization:
   - Exact rational balance q^{1/4} * N^{-1/2} = N * q^{-9/16} => N = q^{13/24}, error q^{-1/48}.
"""

import hashlib
import json
import math
import time
from fractions import Fraction
from pathlib import Path


def mobius(n: int) -> int:
    if n == 1:
        return 1
    d = 2
    cnt = 0
    t = n
    while d * d <= t:
        if t % d == 0:
            t //= d
            cnt += 1
            if t % d == 0:
                return 0
        d += 1
    if t > 1:
        cnt += 1
    return -1 if (cnt % 2 == 1) else 1


def ramanujan_sum(k: int, mod: int) -> int:
    g = math.gcd(abs(k), mod)
    total = 0
    for d in range(1, g + 1):
        if g % d == 0:
            total += d * mobius(mod // d)
    return total


def legendre(a: int, q: int) -> int:
    r = a % q
    if r == 0:
        return 0
    v = pow(r, (q - 1) // 2, q)
    return 1 if v == 1 else -1


def nu_d(d: int, h: int, m: int) -> int:
    return sum(1 for a0 in range(d) if (m * m + a0 * a0 + a0 * h) % d == 0)


def G_sum(c0: int, h: int, m: int) -> int:
    total = 0
    for d in range(1, c0 + 1):
        if c0 % d == 0:
            mu = mobius(c0 // d)
            if mu != 0:
                total += mu * nu_d(d, h, m)
    return total


def verify_section6_complete_exponential_sum():
    # Suite 1A: Lemma 6.2 ((m, q) = 1) & Lemma 6.4 (q | m) across primes q = 3, 5, 7, 11, 13, 17, 19
    l62_checks = 0
    l64_checks = 0
    case_counts = {"I": 0, "II": 0, "III": 0}
    for q in (3, 5, 7, 11, 13, 17, 19):
        chi_neg1 = legendre(-1, q)
        for m in range(q):
            for h in range(q):
                # Direct exact Ramanujan evaluation S_q(m, h; q)
                Sq_ram = sum(legendre(a, q) * ramanujan_sum(m * m + a * a + a * h, q) for a in range(q))
                # Direct root sum q * sum_{a^2 + h*a + m^2 == 0 mod q} chi(a)
                Sq_root = q * sum(legendre(a, q) for a in range(q) if (a * a + h * a + m * m) % q == 0)
                assert Sq_ram == Sq_root
                if m % q != 0:
                    rhs = q * chi_neg1 * (legendre(h + 2 * m, q) + legendre(h - 2 * m, q))
                    assert Sq_ram == rhs
                    D = (h * h - 4 * m * m) % q
                    legD = legendre(D, q)
                    if legD == -1:
                        case_counts["I"] += 1
                    elif legD == 1:
                        case_counts["II"] += 1
                    else:
                        case_counts["III"] += 1
                    l62_checks += 1
                else:
                    rhs_div = q * legendre(-h, q)
                    assert Sq_ram == rhs_div
                    # Verify factor-of-2 difference from Eq. (6.3) whenever q nmid h!
                    rhs_63 = q * chi_neg1 * (legendre(h + 2 * m, q) + legendre(h - 2 * m, q))
                    assert rhs_63 == 2 * rhs_div
                    l64_checks += 1

    # Suite 1B: Full CRT factorization Eq. (6.5): S(m, h; c*q) == c*q*chi(-1)*(chi(h-2m)+chi(h+2m))*G(D; c)
    full_crt_checks = 0
    for q in (3, 5, 7):
        chi_neg1 = legendre(-1, q)
        for c in (1, 2, 3, 4, 5, 6):
            if math.gcd(c, q) != 1:
                continue
            cq = c * q
            for m in (1, 2):
                if m % q == 0:
                    continue
                for h in range(min(cq, 12)):
                    S_full = sum(legendre(a, q) * ramanujan_sum(m * m + a * a + a * h, cq) for a in range(cq))
                    G_val = G_sum(c, h, m)
                    expected = cq * chi_neg1 * (legendre(h - 2 * m, q) + legendre(h + 2 * m, q)) * G_val
                    assert S_full == expected
                    # Also verify nu_c == rho_c(h^2 - 4*m^2)
                    D = h * h - 4 * m * m
                    rho_c = sum(1 for x in range(2 * c) if (x * x - D) % (4 * c) == 0)
                    assert nu_d(c, h, m) == rho_c
                    full_crt_checks += 1

    return {
        "l62_checks": l62_checks,
        "l64_checks": l64_checks,
        "case_counts": case_counts,
        "full_crt_checks": full_crt_checks,
    }


def verify_section11_transformation_and_hadamard():
    # Suite 2A: Exact polynomial identity Eq. (11.1) across 64 rational parameter points
    eq111_checks = 0
    for idx in range(64):
        Q = Fraction(2 + (idx % 5), 1)
        P = Fraction(1 + ((idx // 2) % 3), 2)
        Psi0 = Fraction(-1 + ((idx // 4) % 4), 3)
        Psi1 = Fraction(1 + ((idx // 8) % 3), 4)
        ak = Fraction((idx % 7) - 3, 2)
        bk = Fraction(((idx // 3) % 7) - 3, 2)
        Lam1 = Fraction(1 + (idx % 5), 3)
        Lam2 = Fraction(2 + ((idx // 5) % 6), 2)

        X = Fraction(1, 2) * (Q - P + Psi0)
        L1 = Lam1 - X
        L2 = Lam2 - 2 * X * Lam1 + X * X - Fraction(1, 4) * Psi1

        lhs = (
            Fraction(1, 2) * Q * Q
            + (Fraction(3, 2) * L1 + Fraction(1, 2) * ak + bk) * Q
            + L2 + (ak + bk) * L1 + ak * bk
        )
        rhs = (
            Lam2
            + (Fraction(1, 2) * Q + ak + bk + P - Psi0) * Lam1
            + (Fraction(1, 2) * Q + ak + Fraction(1, 2) * P - Fraction(1, 2) * Psi0)
            * (bk + Fraction(1, 2) * P - Fraction(1, 2) * Psi0)
            - Fraction(1, 4) * Psi1
        )
        assert lhs == rhs
        eq111_checks += 1

    # Suite 2B: Hadamard Positivity & Explicit Surplus Identity (Lemmas 11.4, 11.5)
    # Test finite zero spectra (m central pairs, real positive r_i, complex conjugate pairs w_l = a_l + i*b_l)
    hadamard_checks = 0
    for m in range(0, 4):
        for n_real in range(0, 3):
            for n_cplx in range(1, 4):
                rs = [Fraction(i + 2, i + 1) for i in range(n_real)]
                ws = [(Fraction(l + 1, 2 * l + 1), Fraction(2 * l + 3, l + 2)) for l in range(n_cplx)]
                # Lambda'/Lambda = 4m + sum r_i + sum 2*a_l
                lam1 = 4 * m + sum(rs) + sum(2 * a for a, _ in ws)
                # sum u_j^2 = sum r_i^2 + sum (w_l^2 + conj(w_l)^2) = sum r_i^2 + sum 2*(a_l^2 - b_l^2)
                sum_u2 = sum(r * r for r in rs) + sum(2 * (a * a - b * b) for a, b in ws)
                diff = lam1 * lam1 - 16 * m - sum_u2

                xs = [Fraction(4)] * m + rs + [2 * a for a, _ in ws]
                cross = Fraction(0)
                for i in range(len(xs)):
                    for j in range(i + 1, len(xs)):
                        cross += 2 * xs[i] * xs[j]
                norm_surplus = sum(2 * (a * a + b * b) for a, b in ws)
                assert diff == cross + norm_surplus
                assert diff >= norm_surplus > 0
                hadamard_checks += 1

    # Suite 2C: Critical-strip positivity Re(1/(rho*(1-rho))) > 0 & Siegel-zero cancellation
    strip_checks = 0
    for den in range(2, 12):
        for num in range(1, den):
            beta = Fraction(num, den)
            for gamma_num in range(0, 5):
                gamma = Fraction(gamma_num, 3)
                re_val = beta / (beta * beta + gamma * gamma) + (1 - beta) / ((1 - beta) ** 2 + gamma * gamma)
                assert re_val > 0
                strip_checks += 1
            # Siegel zero cancellation: (1 - beta) * (1 / (beta * (1 - beta))) = 1/beta > 1
            assert (1 - beta) * (Fraction(1, 1) / (beta * (1 - beta))) == Fraction(1, 1) / beta > 1

    return {
        "eq111_checks": eq111_checks,
        "hadamard_checks": hadamard_checks,
        "strip_checks": strip_checks,
    }


def verify_section10_optimization_and_base_change():
    # Balance q^{1/4} * N^{-1/2} == N * q^{-9/16}
    # Write N = q^alpha: 1/4 - alpha/2 == alpha - 9/16 => (3/2)*alpha = 13/16 => alpha = 13/24
    alpha = (Fraction(1, 4) + Fraction(9, 16)) / Fraction(3, 2)
    assert alpha == Fraction(13, 24)
    err_large = Fraction(1, 4) - Fraction(1, 2) * alpha
    err_small = alpha - Fraction(9, 16)
    assert err_large == err_small == Fraction(-1, 48)

    # Real quadratic base change parity: q == 1 (mod 4) => chi(-1) = (-1)^{(q-1)/2} = +1 => even k >= 4
    parity_primes = [q for q in (5, 13, 17, 29, 37, 41, 53, 61) if q % 4 == 1]
    for q in parity_primes:
        assert legendre(-1, q) == 1
    return {
        "optimal_N_exp": str(alpha),
        "power_saving_exp": str(err_large),
        "parity_primes_checked": len(parity_primes),
    }


def main():
    t0 = time.perf_counter()
    res_s6 = verify_section6_complete_exponential_sum()
    res_s11 = verify_section11_transformation_and_hadamard()
    res_s10 = verify_section10_optimization_and_base_change()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "arxiv_id": "2612.01943",
        "title": "Mixed moment of symmetric square and adjoint square L-functions in the level aspect",
        "section6_exponential_sum": res_s6,
        "section11_hadamard_and_main_term": res_s11,
        "section10_optimization": res_s10,
        "overall": "ALL PASS",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "mixed_sym2_ad2_hadamard_positivity_cert.json"
    cert_out = dict(payload)
    cert_out["sha256"] = sha256
    cert_out["elapsed_ms"] = elapsed_ms
    cert_path.write_text(json.dumps(cert_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"SEC6_EXP_SUM: l62={res_s6['l62_checks']} l64={res_s6['l64_checks']} "
        f"cases={res_s6['case_counts']} crt={res_s6['full_crt_checks']}"
    )
    print(
        f"SEC11_AND_OPT: eq111={res_s11['eq111_checks']} hadamard={res_s11['hadamard_checks']} "
        f"strip={res_s11['strip_checks']} opt=({res_s10['optimal_N_exp']},{res_s10['power_saving_exp']})"
    )
    print(f"SHA256: {sha256}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
