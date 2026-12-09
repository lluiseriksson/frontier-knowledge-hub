#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10379 (DualMemoryVideoProximity).

Formalizes the dual-level video proximity reward, boundary distance ratio,
redundancy penalty exponent, weighted fragment proximity sum, and recall term
using pure-stdlib exact integer and Fraction arithmetic.
"""

from fractions import Fraction
import hashlib
import json


def boundary_distance(e_start: int, e_end: int, g_start: int, g_end: int) -> int:
    """Exact L1 endpoint boundary distance between predicted E and ground-truth g_j."""
    return abs(e_start - g_start) + abs(e_end - g_end)


def max_possible_distance(g_start: int, g_end: int, total_T: int) -> int:
    """Normalizing bound D_j = max(g_j^s, T - g_j^e)."""
    return max(g_start, total_T - g_end)


def rho_ratio(dist: int, d_norm: int) -> Fraction:
    """Clamped normalized boundary distance rho_j = min(1, dist / D_j)."""
    assert d_norm > 0
    return min(Fraction(1, 1), Fraction(dist, d_norm))


def redundancy_factor(e_outside_g: int, l_star: int, chi_max: int) -> Fraction:
    """Clamped redundancy penalty chi(E) = min(chi_max, max(1, |E minus G| / L*))."""
    assert l_star > 0 and chi_max >= 1
    return min(Fraction(chi_max, 1), max(Fraction(1, 1), Fraction(e_outside_g, l_star)))


def psi_proximity(weights: list, rhos: list, exponent: int) -> Fraction:
    """Exact sum_j w_j * (1 - rho_j)^exponent."""
    assert len(weights) == len(rhos) and exponent >= 1
    total = Fraction(0, 1)
    for w, r in zip(weights, rhos):
        total += w * ((Fraction(1, 1) - r) ** exponent)
    return total


def q_recall_capped(e_cap_g: int, g_len: int, e_len: int, l_star: int) -> Fraction:
    """Length-capped recall Q = (|E cap G| / |G|) * min(1, L* / |E|)."""
    assert g_len > 0 and e_len > 0 and l_star > 0
    rec = Fraction(e_cap_g, g_len)
    cap = min(Fraction(1, 1), Fraction(l_star, e_len))
    return rec * cap


def r_prox(lam: Fraction, psi: Fraction, q_val: Fraction) -> Fraction:
    """Convex combination r_prox = lam * Psi_prox + (1 - lam) * Q."""
    assert Fraction(0, 1) <= lam <= Fraction(1, 1)
    return lam * psi + (Fraction(1, 1) - lam) * q_val


def run_checks() -> dict:
    # Check 1: Boundary distance, rho clamping, and exact convex proximity reward
    T = 100
    g1 = (20, 40)
    g2 = (70, 90)
    d1 = max_possible_distance(g1[0], g1[1], T)
    d2 = max_possible_distance(g2[0], g2[1], T)
    assert d1 == 60 and d2 == 70
    dist1 = boundary_distance(25, 35, g1[0], g1[1])
    dist2 = boundary_distance(70, 90, g2[0], g2[1])
    assert dist1 == 10 and dist2 == 0
    rho1 = rho_ratio(dist1, d1)
    rho2 = rho_ratio(dist2, d2)
    assert rho1 == Fraction(1, 6) and rho2 == Fraction(0, 1)
    assert rho_ratio(80, d1) == Fraction(1, 1)

    chi = redundancy_factor(6, 4, 3)
    assert chi == Fraction(3, 2)
    w = [Fraction(1, 2), Fraction(1, 2)]
    psi_val = psi_proximity(w, [rho1, rho2], 2)
    # 1/2 * (5/6)^2 + 1/2 * 1 = 1/2 * 25/36 + 1/2 = 61/72
    assert psi_val == Fraction(61, 72)

    # Check 2: Redundancy monotonicity and length-capped recall Q bounds
    q_ok = q_recall_capped(30, 40, 20, 25)
    assert q_ok == Fraction(3, 4)
    q_over = q_recall_capped(30, 40, 50, 25)
    assert q_over == Fraction(3, 8)
    assert q_over < q_ok
    psi_p1 = psi_proximity(w, [rho1, rho2], 1)
    psi_p3 = psi_proximity(w, [rho1, rho2], 3)
    assert psi_p3 < psi_val < psi_p1

    # Check 3: Convex combination invariance and extreme weight limits
    lam = Fraction(3, 5)
    rp = r_prox(lam, psi_val, q_over)
    # 3/5 * 61/72 + 2/5 * 3/8 = 61/120 + 3/20 = 79/120
    assert rp == Fraction(79, 120)
    assert min(psi_val, q_over) <= rp <= max(psi_val, q_over)
    assert r_prox(Fraction(1, 1), psi_val, q_over) == psi_val
    assert r_prox(Fraction(0, 1), psi_val, q_over) == q_over

    cert = {
        "arxiv_id": "2612.10379",
        "module": "DualMemoryVideoProximity",
        "d_norms": [d1, d2],
        "rho": [str(rho1), str(rho2)],
        "chi": str(chi),
        "psi_p2": str(psi_val),
        "q_over": str(q_over),
        "r_prox": str(rp),
        "checks_passed": 3,
    }
    return cert


if __name__ == "__main__":
    out = run_checks()
    canonical = json.dumps(out, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    print(f"CHECKS={out['checks_passed']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
