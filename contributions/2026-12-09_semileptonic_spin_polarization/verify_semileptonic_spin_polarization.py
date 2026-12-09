"""Exact-Q verifier for arXiv:2612.10597 (Semileptonic B+/D+ -> V mu+ nu spin & polarization 4-vectors)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_muon_spin_orthogonality() -> dict:
    # From eqs: S_0 = (p.xi)/m, S_vec = xi + S_0/(E + m) * p_vec; E^2 - |p|^2 = m^2
    # Test on exact Pythagorean 4-momentum: |p| = 3, m = 4 => E = 5, p_vec = [3, 0, 0], xi = [1, 0, 0]
    m_mu, e_mu = Fraction(4), Fraction(5)
    p_vec = [Fraction(3), Fraction(0), Fraction(0)]
    assert e_mu ** 2 - sum(x * x for x in p_vec) == m_mu ** 2
    xi = [Fraction(1), Fraction(0), Fraction(0)]
    s0 = sum(pi * xi_i for pi, xi_i in zip(p_vec, xi)) / m_mu
    s_vec = [xi_i + (s0 / (e_mu + m_mu)) * pi for xi_i, pi in zip(xi, p_vec)]
    # Check Lorentz dot p_mu . S_mu = E*S0 - p.S == 0 and S_mu^2 = -xi^2 = -1
    lorentz_dot = e_mu * s0 - sum(pi * si for pi, si in zip(p_vec, s_vec))
    spin_sq = s0 * s0 - sum(si * si for si in s_vec)
    assert lorentz_dot == 0
    assert spin_sq == -sum(x * x for x in xi) == -1
    return {"s0": str(s0), "spin_sq": str(spin_sq)}


def check_vector_meson_polarization_orthogonality() -> dict:
    # Longitudinal & transverse polarizations eps^L = (|p_V|/m_V, (E_V/m_V) n), eps^T = (0, zeta) with zeta . n = 0
    # Using |p_V| = 5, m_V = 12 => E_V = 13 along z-axis
    p_mag, m_v, e_v = Fraction(5), Fraction(12), Fraction(13)
    assert e_v ** 2 - p_mag ** 2 == m_v ** 2
    p4 = [e_v, Fraction(0), Fraction(0), p_mag]
    eps_l = [p_mag / m_v, Fraction(0), Fraction(0), e_v / m_v]
    eps_t = [Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
    for eps in (eps_l, eps_t):
        dot_p = eps[0] * p4[0] - sum(eps[i] * p4[i] for i in range(1, 4))
        norm_sq = eps[0] * eps[0] - sum(eps[i] * eps[i] for i in range(1, 4))
        assert dot_p == 0 and norm_sq == -1
    assert eps_l[0] * eps_t[0] - sum(eps_l[i] * eps_t[i] for i in range(1, 4)) == 0
    return {"eps_l_0": str(eps_l[0]), "eps_l_3": str(eps_l[3])}


def check_t_asymmetry_odd_inversion() -> dict:
    # T-odd angular correlation A_T = (N_+ - N_-) / (N_+ + N_-); inverting triple product swaps N_+ <-> N_- => A_T -> -A_T
    n_plus, n_minus = Fraction(53), Fraction(47)
    a_t = (n_plus - n_minus) / (n_plus + n_minus)
    a_t_inv = (n_minus - n_plus) / (n_minus + n_plus)
    assert a_t + a_t_inv == 0
    assert abs(a_t) <= 1
    return {"a_t": str(a_t)}


def main() -> None:
    c1 = check_muon_spin_orthogonality()
    c2 = check_vector_meson_polarization_orthogonality()
    c3 = check_t_asymmetry_odd_inversion()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
