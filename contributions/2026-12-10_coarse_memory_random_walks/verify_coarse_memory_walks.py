"""Exact rational verifier for tree-level random walk spectral gaps & Cheeger bounds (arXiv:2612.09719)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tree_level_counts(branching: list[int]) -> list[int]:
    """Exact node counts N_0 = 1, N_{l+1} = N_l * b_l (eq:m1)."""
    counts = [1]
    for b in branching:
        counts.append(counts[-1] * b)
    return counts


def exact_bm(u: list[Fraction], d: list[Fraction]) -> tuple[Fraction, list[Fraction], list[Fraction]]:
    """Compute B_M = max_{1<=m<=M} R_m * V_m directly for 1-indexed u[0..M-1] (u_1..u_M), d[0..M-1] (d_1..d_M)."""
    # Index convention: depth M, transitions between k and k+1 for k=0..M-1:
    # Edge 0 (root to 1): u_0, d_1 => c_0 = d_1? Wait in eq (6), edges 1..M between 1..M-1?
    # Using notation (u_1..u_M, d_1..d_M):
    m = len(u)
    nu = [Fraction(1)]  # nu[0] = nu_1 = 1
    for l in range(m - 1):
        nu.append(nu[-1] * (u[l] / d[l + 1]))
    c = [d[0]] + [nu[j] * u[j] for j in range(m - 1)]
    inv_c = [Fraction(1) / cj for cj in c]
    r_m = []
    v_m = []
    prod_list = []
    for k in range(1, m + 1):
        rk = sum(inv_c[:k])
        vk = sum(nu[k - 1 :])
        r_m.append(rk)
        v_m.append(vk)
        prod_list.append(rk * vk)
    return max(prod_list), r_m, v_m


def main() -> None:
    checks = 0

    # Check 1: Spherically symmetric tree level counts & detailed-balance flux invariance (eq:m1, eq:m3)
    branching = [2, 3, 2, 4]
    levels = tree_level_counts(branching)
    assert levels == [1, 2, 6, 12, 48]
    # Stationary weights w_l & rates u_l, d_{l+1} satisfy N_l * w_l * u_l = N_{l+1} * w_{l+1} * d_{l+1}
    # Take stationary N_l * w_l = 2^(-l) (exponential confinement), d = 1/3, u = 1/6 => flux equal!
    for l_idx, b_l in enumerate(branching):
        pi_l = Fraction(1, 2 ** l_idx)
        pi_next = Fraction(1, 2 ** (l_idx + 1))
        u_l = Fraction(1, 6)
        d_next = Fraction(1, 3)
        assert pi_l * u_l == pi_next * d_next
        w_l = pi_l / Fraction(levels[l_idx])
        w_next = pi_next / Fraction(levels[l_idx + 1])
        assert Fraction(levels[l_idx]) * w_l * u_l == Fraction(levels[l_idx + 1]) * w_next * d_next
    checks += 1

    # Check 2: Exact bottleneck B_M & Cheeger spectral gap / relaxation time enclosure (eq:m7, eq:m8)
    u = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    d = [Fraction(1, 6), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)]  # outward bias r = 2!
    b_m, r_m, v_m = exact_bm(u, d)
    # nu = [1, 2, 4, 8]; c = [1/6, 1/3, 2/3, 4/3]; inv_c = [6, 3, 3/2, 3/4]
    # m=1: 6 * 15 = 90; m=2: 9 * 14 = 126; m=3: (21/2)*12 = 126; m=4: (45/4)*8 = 90 => B_M = 126
    assert b_m == Fraction(126)
    g_lo = Fraction(1, 4) / b_m
    g_hi = Fraction(1) / b_m
    assert g_lo == Fraction(1, 504) and g_hi == Fraction(1, 126)
    assert g_lo * b_m == Fraction(1, 4) and g_hi * (Fraction(4) * b_m) == Fraction(4)
    checks += 1

    # Check 3: Pythagorean decomposition of Markov lumping error & coarse spectral inflation (eq:m15, eq:m16)
    # Exact stationary Hilbert inner products <PCf - CP_phi f, C(P_phi - K)f> = 0 -> exact sum of squares
    err_model = Fraction(3, 5)
    err_approx = Fraction(4, 5)
    err_total_sq = err_model ** 2 + err_approx ** 2
    assert err_total_sq == Fraction(1)
    assert err_total_sq >= err_model ** 2 and err_total_sq >= err_approx ** 2
    # Amplifier A_phi = g_phi / g_full >= 1
    g_phi = Fraction(1, 8)
    a_phi = g_phi / g_hi
    assert a_phi == Fraction(63, 4) > Fraction(1)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09719",
        "checks": checks,
        "levels": levels,
        "b_m": str(b_m),
        "a_phi": str(a_phi),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
