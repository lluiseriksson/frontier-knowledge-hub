#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10370 (AerosolPopulationLatent)."""

from fractions import Fraction
import hashlib
import json


def aerosol_totals(counts: list, masses: list) -> tuple:
    """Exact total number N_tot, total mass M_tot, and mean particle mass M_bar."""
    assert len(counts) == len(masses) and len(counts) > 0
    n_tot = sum(counts)
    m_tot = sum(n * m for n, m in zip(counts, masses))
    assert n_tot > 0
    return n_tot, m_tot, m_tot / n_tot


def distributions(counts: list, masses: list) -> tuple:
    """Number-weighted P_N and mass-weighted P_M particle distributions."""
    n_tot, m_tot, m_bar = aerosol_totals(counts, masses)
    p_n = [n / n_tot for n in counts]
    p_m = [(n * m) / m_tot for n, m in zip(counts, masses)]
    for pn, pm, m in zip(p_n, p_m, masses):
        assert pm == (m / m_bar) * pn
    return p_n, p_m


def check_distribution_bridge() -> dict:
    # Check 1: P_M(x_i) = (m_i / M_bar) P_N(x_i) and exact unit normalization
    counts = [Fraction(10, 1), Fraction(20, 1), Fraction(10, 1)]
    masses = [Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)]
    n_tot, m_tot, m_bar = aerosol_totals(counts, masses)
    assert n_tot == Fraction(40, 1) and m_tot == Fraction(60, 1) and m_bar == Fraction(3, 2)
    p_n, p_m = distributions(counts, masses)
    assert sum(p_n) == Fraction(1, 1) and sum(p_m) == Fraction(1, 1)
    assert p_n == [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    assert p_m == [Fraction(1, 12), Fraction(1, 2), Fraction(5, 12)]
    return {"m_bar": str(m_bar), "p_m_sum": str(sum(p_m))}


def check_linear_mixing_latent() -> dict:
    # Check 2: Exact two-population linear mixing z_N and z_M
    lam1, lam2 = Fraction(2, 5), Fraction(3, 5)
    n1, m1, zn1, zm1 = Fraction(100, 1), Fraction(150, 1), Fraction(4, 1), Fraction(7, 1)
    n2, m2, zn2, zm2 = Fraction(50, 1), Fraction(100, 1), Fraction(10, 1), Fraction(13, 1)
    n_mix = lam1 * n1 + lam2 * n2
    m_mix = lam1 * m1 + lam2 * m2
    z_n_mix = (lam1 * n1 * zn1 + lam2 * n2 * zn2) / n_mix
    z_m_mix = (lam1 * m1 * zm1 + lam2 * m2 * zm2) / m_mix
    assert n_mix == Fraction(70, 1) and m_mix == Fraction(120, 1)
    # 40*4 + 30*10 = 460 -> 460/70 = 46/7; 60*7 + 60*13 = 1200 -> 1200/120 = 10
    assert z_n_mix == Fraction(46, 7) and z_m_mix == Fraction(10, 1)
    assert min(zn1, zn2) <= z_n_mix <= max(zn1, zn2)
    assert min(zm1, zm2) <= z_m_mix <= max(zm1, zm2)
    return {"z_n_mix": str(z_n_mix), "z_m_mix": str(z_m_mix)}


def check_mean_mass_moment_ratio() -> dict:
    # Check 3: E_{P_N}[m] = M_bar and E_{P_M}[1/m] = 1 / M_bar identity
    counts = [Fraction(3, 1), Fraction(6, 1), Fraction(3, 1)]
    masses = [Fraction(2, 1), Fraction(4, 1), Fraction(6, 1)]
    n_tot, m_tot, m_bar = aerosol_totals(counts, masses)
    p_n, p_m = distributions(counts, masses)
    exp_m = sum(pn * m for pn, m in zip(p_n, masses))
    exp_inv_m = sum(pm / m for pm, m in zip(p_m, masses))
    assert exp_m == m_bar == Fraction(4, 1)
    assert exp_inv_m == Fraction(1, 1) / m_bar == Fraction(1, 4)
    return {"exp_m": str(exp_m), "exp_inv_m": str(exp_inv_m)}


def main() -> None:
    c1 = check_distribution_bridge()
    c2 = check_linear_mixing_latent()
    c3 = check_mean_mass_moment_ratio()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
