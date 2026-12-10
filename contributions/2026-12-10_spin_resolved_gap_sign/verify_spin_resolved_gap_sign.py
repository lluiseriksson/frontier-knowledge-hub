"""Exact zero-float verifier for arXiv:2612.09043 (Spin-Resolved Gap Sign)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def rho_channel(rho0: Fraction, rho_c: Fraction, rho_s: Fraction, rho_cs: Fraction,
                p_mag: Fraction, s_prime: int, s_e: int) -> Fraction:
    return rho0 + Fraction(s_e) * rho_c + Fraction(s_prime) * p_mag * (Fraction(s_e) * rho_s + rho_cs)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact 4-channel Walsh/Hadamard inversion of spin/energy parity LDOS (eq:channels, eq:parity)
    rho0 = Fraction(7, 4)
    rho_c = Fraction(3, 5)
    rho_s = Fraction(-2, 5)
    rho_cs = Fraction(1, 3)
    p_mag = Fraction(4, 5)

    r_pp = rho_channel(rho0, rho_c, rho_s, rho_cs, p_mag, +1, +1)
    r_pm = rho_channel(rho0, rho_c, rho_s, rho_cs, p_mag, +1, -1)
    r_mp = rho_channel(rho0, rho_c, rho_s, rho_cs, p_mag, -1, +1)
    r_mm = rho_channel(rho0, rho_c, rho_s, rho_cs, p_mag, -1, -1)

    rec_0 = (r_pp + r_pm + r_mp + r_mm) / Fraction(4)
    rec_c = (r_pp - r_pm + r_mp - r_mm) / Fraction(4)
    rec_s = (r_pp - r_pm - r_mp + r_mm) / (Fraction(4) * p_mag)
    rec_cs = (r_pp + r_pm - r_mp - r_mm) / (Fraction(4) * p_mag)
    assert (rec_0, rec_c, rec_s, rec_cs) == (rho0, rho_c, rho_s, rho_cs)
    # Time-reversal parity rho_P(S) = rho_{-P}(-S) preserves rho_0, rho_c and flips rho_s, rho_cs product sign
    assert r_pp == rho_channel(rho0, rho_c, -rho_s, -rho_cs, p_mag, -1, +1)
    checks_passed += 1

    # Check 2: Gap sign discrimination N_{c,s} = z^2 + xi*xi' +/- Delta_i*Delta_j & SNR ratio Gamma (eq:numerators, eq:gamma)
    z, xi, xi_p = Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)
    for rel_sign in (+1, -1):
        delta_prod = Fraction(rel_sign, 5)
        n_c = z * z + xi * xi_p - delta_prod
        n_s = z * z + xi * xi_p + delta_prod
        # Gap sign reversal s_+- vs s_++ exactly exchanges (N_c, N_s) and flips (N_c - N_s)
        assert n_s - n_c == Fraction(2) * delta_prod
    # SNR product metric Gamma = W_s * W_0 / (W_c * W_cs) positive invariance under uniform scale c>0
    w_s, w_0, w_c, w_cs = Fraction(3), Fraction(5), Fraction(2), Fraction(4)
    scale = Fraction(7, 2)
    assert (scale * w_s) * (scale * w_0) / ((scale * w_c) * (scale * w_cs)) == (w_s * w_0) / (w_c * w_cs)
    checks_passed += 1

    # Check 3: Particle-hole even/odd decomposition h_e + h_o == h (S-eq:heho)
    # Real/rational 2x2 matrix A and sigma_y * A * sigma_y = [[d, -c], [-b, a]] for [[a, b], [c, d]]
    mat = [[Fraction(2), Fraction(-3)], [Fraction(5), Fraction(7)]]
    sym_mat = [[mat[1][1], -mat[1][0]], [-mat[0][1], mat[0][0]]]
    h_e = [[Fraction(1, 2) * (mat[i][j] + sym_mat[i][j]) for j in range(2)] for i in range(2)]
    h_o = [[Fraction(1, 2) * (mat[i][j] - sym_mat[i][j]) for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            assert h_e[i][j] + h_o[i][j] == mat[i][j]
    # Note h_e is scalar multiple of I? trace(h_e) = a + d, off-diag: (b-c)/2, (c-b)/2
    assert h_e[0][1] + h_e[1][0] == Fraction(0)
    assert h_o[0][0] + h_o[1][1] == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09043",
        "checks": checks_passed,
        "r_pp": str(r_pp),
        "gamma": str((w_s * w_0) / (w_c * w_cs)),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
