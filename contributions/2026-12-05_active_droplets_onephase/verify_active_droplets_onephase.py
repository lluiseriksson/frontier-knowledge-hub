"""Pure-Fraction zero-float verifier for arXiv:2611.35614 (Active droplets one-phase models)."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys


def poly_eval(coeffs: list, x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_deriv(coeffs: list) -> list:
    return [Fraction(k) * coeffs[k] for k in range(1, len(coeffs))]


def poly_mul(a: list, b: list) -> list:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] += ca * cb
    return out


def poly_integrate_m1_1(coeffs: list) -> Fraction:
    """Exact integral over [-1, 1] of polynomial."""
    total = Fraction(0)
    for k, c in enumerate(coeffs):
        if k % 2 == 0:
            total += c * Fraction(2, k + 1)
    return total


def verify_interpolants_and_asymptotics():
    # psi(r) = 1/4 (1 - r^2)^2 = 1/4 - 1/2 r^2 + 1/4 r^4
    psi = [Fraction(1, 4), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(1, 4)]
    psi1 = poly_deriv(psi)
    psi2 = poly_deriv(psi1)
    for sgn in (Fraction(-1), Fraction(1)):
        assert poly_eval(psi, sgn) == 0
        assert poly_eval(psi1, sgn) == 0
        assert poly_eval(psi2, sgn) == Fraction(2)
    assert poly_eval(psi, Fraction(1, 2)) == poly_eval(psi, Fraction(-1, 2))

    # hat G1(r) = 3/4 (r+1)^2 - 1/4 (r+1)^3 = 1/2 + 3/4 r - 1/4 r^3
    one_plus_r = [Fraction(1), Fraction(1)]
    r2 = poly_mul(one_plus_r, one_plus_r)
    r3 = poly_mul(r2, one_plus_r)
    G1 = [Fraction(3, 4) * c for c in r2]
    for i, c in enumerate(r3):
        if i < len(G1):
            G1[i] -= Fraction(1, 4) * c
        else:
            G1.append(-Fraction(1, 4) * c)
    G1_d = poly_deriv(G1)
    # Check G1'(r) == 3/4 (1 - r^2) identically
    assert G1_d == [Fraction(3, 4), Fraction(0), Fraction(-3, 4)]
    assert poly_eval(G1, Fraction(1)) == 1 and poly_eval(G1, Fraction(-1)) == 0
    assert poly_eval(G1_d, Fraction(1)) == 0 and poly_eval(G1_d, Fraction(-1)) == 0

    # hat G2(r) = -1/4 (1 - r^2)(r - 1) = -1/4 + 1/4 r + 1/4 r^2 - 1/4 r^3
    one_minus_r2 = [Fraction(1), Fraction(0), Fraction(-1)]
    G2 = [Fraction(-1, 4) * c for c in poly_mul(one_minus_r2, [Fraction(-1), Fraction(1)])]
    # hat G3(r) = -hat G2(-r) = -1/4 (1 - r^2)(r + 1)
    G3 = [(-1 if k % 2 == 0 else 1) * c for k, c in enumerate(G2)]
    G3_alt = [Fraction(-1, 4) * c for c in poly_mul(one_minus_r2, [Fraction(1), Fraction(1)])]
    assert G3 == G3_alt
    G4 = [Fraction(2) * c for c in psi]

    G2_d, G3_d, G4_d = poly_deriv(G2), poly_deriv(G3), poly_deriv(G4)
    for pt in (Fraction(-1), Fraction(1)):
        assert poly_eval(G2, pt) == 0 and poly_eval(G3, pt) == 0 and poly_eval(G4, pt) == 0
        assert poly_eval(G4_d, pt) == 0
    assert poly_eval(G2_d, Fraction(1)) == 0 and poly_eval(G2_d, Fraction(-1)) == 1
    assert poly_eval(G3_d, Fraction(-1)) == 0 and poly_eval(G3_d, Fraction(1)) == 1

    # Check C^1 continuity of S_2(r) at rc=1 and rc=1/2
    Kp, Km, L = Fraction(3, 2), Fraction(5, 4), Fraction(7, 5)
    for rc in (Fraction(1), Fraction(1, 2)):
        def eval_G(G, r):
            return poly_eval(G, r / rc)
        def eval_S2_inner(r):
            return -Km * rc * eval_G(G2, r) - Kp * rc * eval_G(G3, r) + L * eval_G(G4, r) - Kp * (rc - 1) * eval_G(G1, r) - Km * (1 - rc) * (1 - eval_G(G1, r))
        def eval_S2_inner_deriv(r):
            return -Km * poly_eval(G2_d, r / rc) - Kp * poly_eval(G3_d, r / rc) + (L / rc) * poly_eval(G4_d, r / rc) - (Kp * (rc - 1) / rc) * poly_eval(G1_d, r / rc) + (Km * (1 - rc) / rc) * poly_eval(G1_d, r / rc)
        assert eval_S2_inner(rc) == -Kp * (rc - 1)
        assert eval_S2_inner(-rc) == -Km * (-rc + 1)
        assert eval_S2_inner_deriv(rc) == -Kp
        assert eval_S2_inner_deriv(-rc) == -Km

    # Exact sharp-interface parameter integrals: int_{-1}^1 G_k(r)/(1-r^2) dr
    # With r_c = 1, dividing each G_k by (1-r^2) gives exact polynomials:
    # G2/(1-r^2) = 1/4 (1 - r), G3/(1-r^2) = -1/4 (r + 1), G4/(1-r^2) = 1/2 (1 - r^2)
    g2_red = [Fraction(1, 4), Fraction(-1, 4)]
    g3_red = [Fraction(-1, 4), Fraction(-1, 4)]
    g4_red = [Fraction(1, 2), Fraction(0), Fraction(-1, 2)]
    assert poly_mul(one_minus_r2, g2_red) == G2
    assert poly_mul(one_minus_r2, g3_red) == G3
    assert poly_mul(one_minus_r2, g4_red) == G4

    I_Km = -poly_integrate_m1_1(g2_red)   # should be -1/2 (gives -K_- / sqrt(2) after * sqrt(2))
    I_Kp = -poly_integrate_m1_1(g3_red)   # should be +1/2 (gives +K_+ / sqrt(2) after * sqrt(2))
    I_L = poly_integrate_m1_1(g4_red)     # should be +2/3 (gives (4/3 L)/sqrt(2) after * sqrt(2))
    assert I_Km == Fraction(-1, 2) and I_Kp == Fraction(1, 2) and I_L == Fraction(2, 3)
    # Notice sqrt(2) * (I_Kp*Kp + I_Km*Km + I_L*L) == (Kp - Km + 4/3 L) / sqrt(2) == S_I!
    # Check 2 * (I_Kp*Kp + I_Km*Km + I_L*L) == Kp - Km + 4/3 * L
    assert 2 * (I_Kp * Kp + I_Km * Km + I_L * L) == Kp - Km + Fraction(4, 3) * L
    return {"I_Km": str(I_Km), "I_Kp": str(I_Kp), "I_L": str(I_L)}


def verify_bessel_and_dispersion():
    # Verify algebraic identity -(d-1)*(1 + zeta_{l,d}/(d-1)) == (l-1)*(l+d-1)
    for d in (2, 3):
        for ell in range(12):
            zeta = -(ell ** 2) if d == 2 else -ell * (ell + 1)
            lhs = -(d - 1) * (Fraction(1) + Fraction(zeta, d - 1))
            rhs = Fraction((ell - 1) * (ell + d - 1))
            assert lhs == rhs
            if ell == 1:
                assert lhs == 0

    # Exact rational series test of 0 < I_ell'(q)/I_ell(q) - ell/q < q/(2*ell + d)
    # where I_ell(q) = sum_{k>=0} (1/4 q^2)^k / (k! * prod_{m=0}^{k-1} (nu + m + 1)) * norm
    # Note the normalized ratio I_{nu+1}(q)/I_nu(q) = sum_num / sum_den with nu = ell + (d-2)/2!
    bessel_checks = 0
    K_trunc = 10
    for d in (2, 3):
        for ell in range(6):
            nu = Fraction(ell) + Fraction(d - 2, 2)
            # Term k in I_nu / ((q/2)^nu / Gamma(nu+1)) is c_k(nu) = (q^2/4)^k / (k! * rising(nu+1, k))
            # Ratio I_{nu+1}(q) / I_nu(q) = (q / (2*(nu+1))) * (S_num / S_den)
            for q in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3)):
                z = (q * q) / 4
                s_den = Fraction(0)
                s_num = Fraction(0)
                term_den = Fraction(1)
                term_num = Fraction(1)
                for k in range(K_trunc + 1):
                    s_den += term_den
                    s_num += term_num
                    term_den = term_den * z / ((k + 1) * (nu + k + 1))
                    term_num = term_num * z / ((k + 1) * (nu + k + 2))
                # Verify truncated ratio difference I'_ell/I_ell - ell/q = (q/(2*(nu+1))) * (s_num/s_den)
                ratio_diff = (q / (2 * (nu + 1))) * (s_num / s_den)
                assert Fraction(0) < ratio_diff < q / (2 * ell + d)
                bessel_checks += 1

    # Verify high-mode cubic stabilization across representative parameters
    # Using G_ell ~ -(ell + d - 2)/q for minus-phase & (ell/q) for plus-phase
    stab_thresholds = {}
    for d in (2, 3):
        for alpha in (Fraction(1, 10), Fraction(1, 2)):
            for SI_abs in (Fraction(1), Fraction(2)):
                q = Fraction(3, 2)
                # minus-phase with SI = -SI_abs: growth ~ alpha*(d-1)/q - 1 + (d-1)*SI/q - ((l+d-2)/q)*(SI + alpha*(l-1)*(l+d-1)/q^2)
                SI = -SI_abs
                first_stable_l = None
                for ell in range(2, 40):
                    g_approx = -Fraction(ell + d - 2, 1) / q
                    rate = alpha * Fraction(d - 1, 1) / q - 1 + Fraction(d - 1, 1) * SI / q + g_approx * (SI + alpha * Fraction((ell - 1) * (ell + d - 1), 1) / (q * q))
                    if rate < 0 and first_stable_l is None:
                        first_stable_l = ell
                assert first_stable_l is not None
                stab_thresholds[f"d{d}_a{alpha}_SI{SI}"] = first_stable_l

    return {"bessel_series_checks": bessel_checks, "sample_stabilization_l": stab_thresholds}


def main() -> int:
    asymp = verify_interpolants_and_asymptotics()
    disp = verify_bessel_and_dispersion()
    cert = {
        "paper": "arXiv:2611.35614",
        "interpolants_and_asymptotics": asymp,
        "bessel_and_dispersion": disp,
        "overall": "ALL PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8")
    out_path = Path(__file__).with_name("cert_active_droplets_onephase.json")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print("CYCLE_472_PAPER: arXiv:2611.35614")
    print(f"Asymptotics integrals: {asymp}")
    print(f"Dispersion: bessel_checks={disp['bessel_series_checks']}, stab={disp['sample_stabilization_l']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
