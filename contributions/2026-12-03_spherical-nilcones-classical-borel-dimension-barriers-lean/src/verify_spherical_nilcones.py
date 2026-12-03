#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DC-5 (arXiv:2612.01908, Eric Yen-Yo Chen):
Classification of spherical nilcones.

Verifies in exact integer arithmetic:
1. Exact Borel subgroup dimensions for G = G' * G_m across all classical simple
   types A_n, B_n, C_n, D_n:
     dim B_{G'} = rank + |Phi^+| = (dim G' + rank) / 2,
     dim B_G    = dim B_{G'} + 1.
   - Type A_n (sl_{n+1}): dim G' = n*(n+2), |Phi^+| = n*(n+1)/2, dim B_G = (n+1)*(n+2)/2.
   - Type B_n / C_n:      dim G' = n*(2n+1), |Phi^+| = n^2,      dim B_G = n^2 + n + 1.
   - Type D_n:            dim G' = n*(2n-1), |Phi^+| = n*(n-1),  dim B_G = n^2 + 1.
2. Exact Borel-dimension sphericity barrier for adjoint nilcones N(g'):
   For any semisimple Lie algebra g', dim N(g') = dim g' - rank = 2*|Phi^+|.
   Comparing dim N(g') <= dim B_G = rank + |Phi^+| + 1 <=> |Phi^+| <= rank + 1:
   - Type A_n: n*(n+1)/2 <= n + 1  <=>  n <= 2 (ONLY sl_2 and sl_3!).
   - Type B_n / C_n: n^2 <= n + 1  <=>  n = 1 (ONLY sl_2!).
   - Type D_n (n >= 3): n*(n-1) <= n + 1  <=>  IMPOSSIBLE for all n >= 3!
   Thus adjoint nilcones N(g') are NON-SPHERICAL for every classical simple Lie
   algebra of rank n >= 3 (and every B_n/C_n with n >= 2)!
3. Exact classical representations on Type A_n (G = SL_{n+1} * G_m):
   - Sym^2(C^{n+1}): dim = (n+1)*(n+2)/2 == dim B_G (EXACT match for ALL n >= 1!).
   - Lambda^2(C^{n+1}): dim = n*(n+1)/2 < dim B_G for ALL n >= 1!
   - Sym^3(C^{n+1}) nilcone codim 1: dim - 1 = C(n+3,3) - 1 == dim B_G at n = 1
     (binary cubics, dim = 3 = dim B_G), and STRICTLY > dim B_G for ALL n >= 2!
"""

import hashlib
import json
import math


def run_all():
    checks = {}

    # 1. Classical types A_n, B_n, C_n, D_n Borel & adjoint nilcone dimensions
    an_spherical_adj = []
    bc_spherical_adj = []
    dn_spherical_adj = []
    for n in range(1, 25):
        # Type A_n
        dim_A = (n + 1) ** 2 - 1
        pos_A = n * (n + 1) // 2
        assert dim_A == n + 2 * pos_A
        dim_BG_A = n + pos_A + 1
        assert dim_BG_A == (n + 1) * (n + 2) // 2
        dim_N_A = 2 * pos_A
        assert dim_N_A == dim_A - n
        if dim_N_A <= dim_BG_A:
            an_spherical_adj.append(n)
        assert (dim_N_A <= dim_BG_A) == (n <= 2)

        # Type B_n / C_n
        dim_BC = n * (2 * n + 1)
        pos_BC = n * n
        assert dim_BC == n + 2 * pos_BC
        dim_BG_BC = n + pos_BC + 1
        dim_N_BC = 2 * pos_BC
        if dim_N_BC <= dim_BG_BC:
            bc_spherical_adj.append(n)
        assert (dim_N_BC <= dim_BG_BC) == (n == 1)

        # Type D_n (for n >= 3)
        if n >= 3:
            dim_D = n * (2 * n - 1)
            pos_D = n * (n - 1)
            assert dim_D == n + 2 * pos_D
            dim_BG_D = n + pos_D + 1
            dim_N_D = 2 * pos_D
            if dim_N_D <= dim_BG_D:
                dn_spherical_adj.append(n)
            assert dim_N_D > dim_BG_D

    assert an_spherical_adj == [1, 2]
    assert bc_spherical_adj == [1]
    assert dn_spherical_adj == []
    checks["adjoint_nilcone_borel_pass_A"] = an_spherical_adj
    checks["adjoint_nilcone_borel_pass_BC"] = bc_spherical_adj
    checks["adjoint_nilcone_borel_pass_D"] = dn_spherical_adj

    # 2. Type A_n classical representations: Sym^2, Lambda^2, Sym^3 nilcone
    rep_checks = 0
    sym3_pass = []
    for n in range(1, 25):
        dim_BG = (n + 1) * (n + 2) // 2
        dim_sym2 = math.comb(n + 2, 2)
        dim_ext2 = math.comb(n + 1, 2)
        dim_sym3_nil = math.comb(n + 3, 3) - 1
        assert dim_sym2 == dim_BG
        assert dim_ext2 < dim_BG
        if dim_sym3_nil <= dim_BG:
            sym3_pass.append(n)
        assert (dim_sym3_nil <= dim_BG) == (n == 1)
        rep_checks += 1
    assert sym3_pass == [1]
    checks["type_A_rep_checks"] = rep_checks
    checks["sym3_nilcone_borel_pass"] = sym3_pass

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
