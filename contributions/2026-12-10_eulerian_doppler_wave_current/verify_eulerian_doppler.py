"""Exact rational verifier for Eulerian-Doppler wave-current kinetic identity, Legendre variations, Galilean Doppler cancellation, and surf-zone bath ratio (arXiv:2612.09523)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def norm2(a: list[Fraction]) -> Fraction:
    return dot(a, a)


def main() -> None:
    checks = 0

    # Check 1: eq:ps & eq:kinetic_H0 exact 3D Hamiltonian kinetic identity
    # (1/2) D |u|^2 + u.p == m.(m+2p)/(2D) == (|m+p|^2 - |p|^2)/(2D), where m = D*u, s = p/D, v = u + s
    D = Fraction(5, 2)
    u = [Fraction(3, 4), Fraction(-1, 2), Fraction(1, 5)]
    p = [Fraction(1, 3), Fraction(2, 5), Fraction(-1, 4)]
    m = [D * ui for ui in u]
    s = [pi / D for pi in p]
    v = [u[i] + s[i] for i in range(3)]
    assert [mi + pi for mi, pi in zip(m, p)] == [D * vi for vi in v]

    lhs = Fraction(1, 2) * D * norm2(u) + dot(u, p)
    mid = dot(m, [m[i] + 2 * p[i] for i in range(3)]) / (2 * D)
    rhs = (norm2([m[i] + p[i] for i in range(3)]) - norm2(p)) / (2 * D)
    assert lhs == mid == rhs
    checks += 1

    # Check 2: eq:H0_derivs & conservative bath transfer beta_0 = sigma - k.s independent of Eulerian current u!
    # Discrete wave-action spectrum of 2 modes:
    sigmas = [Fraction(3), Fraction(5, 2)]
    ks = [
        [Fraction(2), Fraction(-1), Fraction(0)],
        [Fraction(-1), Fraction(3), Fraction(1)],
    ]
    Ns = [Fraction(1, 6), Fraction(1, 10)]
    p_wave = [sum(ks[a][j] * Ns[a] for a in range(2)) for j in range(3)]
    m2 = [D * ui for ui in u]
    s2 = [pi / D for pi in p_wave]
    v2 = [u[i] + s2[i] for i in range(3)]

    def total_energy(m_vec: list[Fraction], N_vec: list[Fraction], eb_val: Fraction) -> Fraction:
        pv = [sum(ks[a][j] * N_vec[a] for a in range(2)) for j in range(3)]
        e_kin_int = (norm2([m_vec[i] + pv[i] for i in range(3)]) - norm2(pv)) / (2 * D)
        e_int = sum(sigmas[a] * N_vec[a] for a in range(2))
        return e_kin_int + e_int + eb_val

    # First-order transfer: remove action dN < 0 from mode alpha=0 and transfer pseudomomentum dm = -k_0 * dN to current
    dN = Fraction(-1, 100)
    dm = [-ks[0][j] * dN for j in range(3)]
    omega0 = sigmas[0] + dot(ks[0], u)
    # Exact Legendre derivatives delta H_0 / delta m = v and delta H_0 / delta N_0 = omega_0:
    beta0 = sigmas[0] - dot(ks[0], s2)
    deb_rate = -(dot(v2, dm) + omega0 * dN)
    # Must equal -beta0 * dN independently of u (Galilean invariance of wave-current energy transfer)!
    assert deb_rate == -beta0 * dN

    # Also test exact finite quadratic perturbation vs linear tangent term:
    N_new = [Ns[0] + dN, Ns[1]]
    m_new = [m2[j] + dm[j] for j in range(3)]
    # Because m + p is invariant under dm = -k_0 * dN, |m+p|^2 does NOT change at all!
    p_new = [sum(ks[a][j] * N_new[a] for a in range(2)) for j in range(3)]
    assert [m_new[j] + p_new[j] for j in range(3)] == [m2[j] + p_wave[j] for j in range(3)]
    # Therefore exact delta H_0 (at constant eb) = -(norm2(p_new) - norm2(p_wave))/(2D) + sigma_0 * dN!
    eb0 = Fraction(10)
    dh_no_eb = total_energy(m_new, N_new, eb0) - total_energy(m2, Ns, eb0)
    expected_deb = -dh_no_eb
    # Matches tangent -beta0 * dN up to exact quadratic wave-wave Stokes self-energy |dp|^2/(2D)!
    dp = [p_new[j] - p_wave[j] for j in range(3)]
    assert expected_deb - deb_rate == norm2(dp) / (2 * D)
    checks += 1

    # Check 3: eq:beachks monochromatic surf-zone bath dissipation fraction s.F / D_intr = gamma_br^2 / 8
    gamma_br = Fraction(78, 100)
    frac_sf = (gamma_br ** 2) / 8
    assert frac_sf == Fraction(1521, 20000)
    bath_frac = 1 - frac_sf
    assert Fraction(9, 10) < bath_frac < 1
    checks += 1

    payload = {
        "lhs_kin": str(lhs),
        "beta0": str(beta0),
        "deb_gap": str(expected_deb - deb_rate),
        "surf_frac": str(frac_sf),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
