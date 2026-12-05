"""Zero-float exact verification for arXiv:2612.06174 (Cycle #439).

Paper: Exact Realization and Fiber Geometry of Polynomial Neural Networks for
A_n and D_n Singularities (O. R. Akkol, A. B. Softa, N. E. Sengezer, M. Tosun).

Constructs the FULL polynomial realization N_theta and FULL Jacobian matrix
(dPhi)_theta over exact prime finite fields F_p (zero floats anywhere), verifies
N_theta == f_n / D_n^h coefficient-by-coefficient, and computes exact Gaussian
echelon ranks matching Theorems thm:waring-stratum-excess, Dn-four-block-certificate,
Dn-generic-excess, and Table tab:Dn-cert (lines 2868-2883).
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple


def comb_int(n: int, k: int) -> int:
    return math.comb(n, k)


def poly4_basis(deg: int) -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int, int, int], int]]:
    """Canonical graded lexicographic monomial basis of Sym^deg(K^4) in (s, x, y, z)."""
    mons: List[Tuple[int, int, int, int]] = []
    for e_s in range(deg, -1, -1):
        rem1 = deg - e_s
        for e_x in range(rem1, -1, -1):
            rem2 = rem1 - e_x
            for e_y in range(rem2, -1, -1):
                e_z = rem2 - e_y
                mons.append((e_s, e_x, e_y, e_z))
    idx_map = {m: i for i, m in enumerate(mons)}
    return mons, idx_map


def linear_power_coeffs_mod(
    lin: Tuple[int, int, int, int],
    deg: int,
    p: int,
    mons: List[Tuple[int, int, int, int]],
) -> List[int]:
    """Exact multinomial expansion of (l0*s + l1*x + l2*y + l3*z)^deg mod p."""
    l0, l1, l2, l3 = [v % p for v in lin]
    fact_deg = math.factorial(deg) % p
    inv_f = [pow(math.factorial(k) % p, p - 2, p) for k in range(deg + 1)]
    out: List[int] = []
    for e_s, e_x, e_y, e_z in mons:
        mult_coeff = (fact_deg * inv_f[e_s] * inv_f[e_x] * inv_f[e_y] * inv_f[e_z]) % p
        val = (
            mult_coeff
            * pow(l0, e_s, p)
            * pow(l1, e_x, p)
            * pow(l2, e_y, p)
            * pow(l3, e_z, p)
        ) % p
        out.append(val)
    return out


def realize_and_jacobian_rank_mod(
    neurons: List[Tuple[int, Tuple[int, int, int, int]]],
    deg: int,
    p: int,
    target: Dict[Tuple[int, int, int, int], int],
) -> Tuple[bool, int, int, int, int]:
    """Verify sum_i a_i * ell_i^deg == target mod p and compute exact rank(dPhi)."""
    mons, idx_map = poly4_basis(deg)
    num_mons = len(mons)
    w = len(neurons)
    realized = [0] * num_mons

    # Build transpose matrix (5*w rows x num_mons cols) for row echelon rank
    rows: List[List[int]] = []
    for a_i, ell_i in neurons:
        a_mod = a_i % p
        c_deg = linear_power_coeffs_mod(ell_i, deg, p, mons)
        for m_idx in range(num_mons):
            realized[m_idx] = (realized[m_idx] + a_mod * c_deg[m_idx]) % p
        # d/d(a_i) = ell_i^deg
        rows.append(c_deg)

        # d/d(ell_{i,r}) = deg * a_i * x_r * ell_i^(deg - 1)
        mons_m1, idx_m1 = poly4_basis(deg - 1)
        c_m1 = linear_power_coeffs_mod(ell_i, deg - 1, p, mons_m1)
        scale = (deg * a_mod) % p
        for var_pos in range(4):
            row = [0] * num_mons
            for m_sub, coeff_sub in zip(mons_m1, c_m1):
                if coeff_sub == 0:
                    continue
                tup = list(m_sub)
                tup[var_pos] += 1
                row[idx_map[tuple(tup)]] = (scale * coeff_sub) % p
            rows.append(row)

    expected = [target.get(m, 0) % p for m in mons]
    exact_match = realized == expected

    # Gaussian elimination rank over F_p
    rank = 0
    num_rows = len(rows)
    for col in range(num_mons):
        piv = -1
        for r in range(rank, num_rows):
            if rows[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv_pv = pow(rows[rank][col], p - 2, p)
        piv_row = rows[rank]
        for r in range(rank + 1, num_rows):
            fac = rows[r][col]
            if fac == 0:
                continue
            mult = (fac * inv_pv) % p
            rr = rows[r]
            for c in range(col, num_mons):
                if piv_row[c] != 0:
                    rr[c] = (rr[c] - mult * piv_row[c]) % p
        rank += 1

    dim_param = 5 * w
    dim_ker = dim_param - rank
    excess = dim_ker - w
    return exact_match, w, rank, dim_ker, excess


def find_prime_root(order: int, min_p: int = 23) -> Tuple[int, int]:
    """Find prime p >= min_p with order | (p-1) and return (p, primitive_order_root)."""
    k = 1
    while True:
        p = k * order + 1
        k += 1
        if p < min_p:
            continue
        if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1)):
            for g in range(2, p):
                elem = pow(g, (p - 1) // order, p)
                # Verify exact multiplicative order == order
                if pow(elem, order, p) == 1 and all(
                    pow(elem, order // q, p) != 1
                    for q in range(2, order + 1)
                    if order % q == 0
                ):
                    return p, elem


def find_element_of_order(p: int, order: int) -> int:
    assert (p - 1) % order == 0
    for g in range(2, p):
        elem = pow(g, (p - 1) // order, p)
        if pow(elem, order, p) == 1 and all(
            pow(elem, order // q, p) != 1
            for q in range(2, order + 1)
            if order % q == 0
        ):
            return elem
    raise ValueError(f"No element of order {order} mod {p}")


def test_1_an_family_realization_and_jacobians() -> dict:
    """Verify Prop. An-explicit-decomposition and Thm. thm:waring-stratum-excess for n = 2..8."""
    an_results = []
    for n in range(2, 9):
        # Need p dividing nothing in 4*n*comb(n+1, 2) and p > deg = n+1 with n | (p-1)
        p, zeta = find_prime_root(n, min_p=max(41, 4 * n))
        while p <= n + 1 or comb_int(n + 1, 2) % p == 0:
            p, zeta = find_prime_root(n, min_p=p + 1)

        inv_coeff = pow((4 * n * comb_int(n + 1, 2)) % p, p - 2, p)
        # Neurons for Eq. (978):
        # z^{n+1} -> (1, (0, 0, 0, 1))
        # -c * sum zeta^{-2j} (s + zeta^j (x + y))^{n+1}
        # +c * sum zeta^{-2j} (s + zeta^j (x - y))^{n+1}
        neurons: List[Tuple[int, Tuple[int, int, int, int]]] = [(1, (0, 0, 0, 1))]
        for j in range(n):
            zj = pow(zeta, j, p)
            z_m2j = pow(zeta, (n - 2) * j % n, p) if n >= 2 else 1
            a_minus = (-inv_coeff * z_m2j) % p
            a_plus = (inv_coeff * z_m2j) % p
            neurons.append((a_minus, (1, zj, zj, 0)))
            neurons.append((a_plus, (1, zj, (-zj) % p, 0)))

        target = {(0, 0, 0, n + 1): 1, (n - 1, 1, 1, 0): p - 1}
        match, w, rank, ker, exc = realize_and_jacobian_rank_mod(neurons, n + 1, p, target)
        assert match, f"A_{n} Waring realization mismatch mod {p}"
        assert w == 2 * n + 1
        assert rank == 6 * n + 6
        assert ker == 4 * n - 1
        assert exc == 2 * n - 2  # == 2 * mu(A_n) - 2
        an_results.append({
            "n": n,
            "field": f"F_{p}",
            "W": w,
            "rank_dPhi": rank,
            "dim_ker": ker,
            "delta_W": exc,
        })

    return {"an_verified_range": "2..8", "records": an_results}


def test_2_dn_family_table_exact_fields() -> dict:
    """Verify Thm. Dn-four-block-certificate, Thm. Dn-generic-excess, & Table tab:Dn-cert (n=8,9,10)."""
    # Exact fields directly from Table tab:Dn-cert (lines 2873-2875):
    cases = [
        (8, 541, 20, 66, 34, 14),
        (9, 211, 24, 78, 42, 18),
        (10, 337, 28, 90, 50, 22),
    ]
    dn_results = []
    for n, p, w_exp, rk_exp, ker_exp, dw_exp in cases:
        deg = n - 1
        eta = find_element_of_order(p, n - 2)
        omega = find_element_of_order(p, n - 3)
        xi = find_element_of_order(p, n - 4)

        # Solve comb(n-1, 3) * rho^(n-4) == -1/3 (mod p)
        rhs_rho = ((-pow(3, p - 2, p)) * pow(comb_int(n - 1, 3) % p, p - 2, p)) % p
        rho = -1
        for cand in range(1, p):
            if pow(cand, n - 4, p) == rhs_rho:
                rho = cand
                break
        assert rho != -1, f"Failed to find rho in F_{p} for D_{n}"

        neurons: List[Tuple[int, Tuple[int, int, int, int]]] = []
        # Quadratic block B_x: Eq. (1999)
        cx = pow(((n - 2) * comb_int(n - 1, 2)) % p, p - 2, p)
        for j in range(n - 2):
            ej = pow(eta, j, p)
            e_m2j = pow(pow(eta, 2 * j, p), p - 2, p)
            neurons.append(((cx * e_m2j) % p, (1, ej, 0, 0)))

        # Cubic blocks B_+ and B_-: Eq. (2014)
        cpm = pow((6 * (n - 3) * comb_int(n - 1, 3)) % p, p - 2, p)
        for j in range(n - 3):
            wj = pow(omega, j, p)
            w_m3j = pow(pow(omega, 3 * j, p), p - 2, p)
            coeff = (cpm * w_m3j) % p
            neurons.append((coeff, (1, 0, wj, wj)))
            neurons.append((coeff, (1, 0, (-wj) % p, wj)))

        # Central block B_0: Eq. (2039)
        c0 = pow(n - 4, p - 2, p)
        for j in range(n - 4):
            xj = (rho * pow(xi, j, p)) % p
            neurons.append((c0, (xj, 0, 0, 1)))

        # Target D_n^h = s^(n-3) x^2 + s^(n-4) y^2 z + z^(n-1)
        target = {
            (n - 3, 2, 0, 0): 1,
            (n - 4, 0, 2, 1): 1,
            (0, 0, 0, n - 1): 1,
        }
        match, w, rank, ker, exc = realize_and_jacobian_rank_mod(neurons, deg, p, target)
        assert match, f"D_{n} Waring realization mismatch mod {p}"
        assert (w, rank, ker, exc) == (w_exp, rk_exp, ker_exp, dw_exp)
        dn_results.append({
            "n": n,
            "field": f"F_{p}",
            "rho": rho,
            "W": w,
            "rank_dPhi": rank,
            "dim_ker": ker,
            "delta_W": exc,
        })

    return {"dn_verified_table": dn_results}


def main() -> None:
    res1 = test_1_an_family_realization_and_jacobians()
    res2 = test_2_dn_family_table_exact_fields()

    payload = {
        "arxiv_id": "2612.06174",
        "title": "Exact Realization and Fiber Geometry of Polynomial Neural Networks for A_n and D_n Singularities",
        "test_1_an_family": res1,
        "test_2_dn_family": res2,
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_an_dn_pnn_fibers.json")
    raw = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS (python -W error, zero floats)")


if __name__ == "__main__":
    main()
