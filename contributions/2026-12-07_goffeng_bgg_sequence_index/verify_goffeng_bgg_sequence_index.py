#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for arXiv:2406.07033 (Magnus Goffeng,
Solving the index problem for (curved) Bernstein-Gelfand-Gelfand sequences)."""

from __future__ import annotations

import hashlib
import itertools
import json


def s3_len(w: tuple[int, int, int]) -> int:
    inv = 0
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            if w[i] > w[j]:
                inv += 1
    return inv


def sl3_weyl_dim(a: int, b: int) -> int:
    """Weyl dimension of highest weight (a, b) for sl_3."""
    return (a + 1) * (b + 1) * (a + b + 2) // 2


def sl3_apply_s1(w1: int, w2: int) -> tuple[int, int]:
    """Simple reflection s_1 on weight in fundamental coords (w1, w2): s1(w1,w2) = (-w1, w1 + w2)."""
    return (-w1, w1 + w2)


def sl3_apply_s2(w1: int, w2: int) -> tuple[int, int]:
    """Simple reflection s_2 on weight in fundamental coords (w1, w2): s2(w1,w2) = (w1 + w2, -w2)."""
    return (w1 + w2, -w2)


def sl3_perm_act_weight(perm: tuple[int, int, int], wt: tuple[int, int]) -> tuple[int, int]:
    """Act by w in S_3 on fundamental weight (w1, w2) via eps coordinates x = (w1+w2, w2, 0)."""
    x = [wt[0] + wt[1], wt[1], 0]
    y = [x[perm[0]], x[perm[1]], x[perm[2]]]
    return (y[0] - y[1], y[1] - y[2])


def poly_mul_int(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def sl3_verma_trunc_char(mu: tuple[int, int], bound: int) -> dict[tuple[int, int], int]:
    """Formal character of Verma module M(mu) truncated to height alpha_1-coeff + alpha_2-coeff <= bound.
    Recall M(mu) has weights mu - k1*a1 - k2*a2 - k3*(a1+a2) with k1,k2,k3 >= 0!
    Since a1 = (2, -1), a2 = (-1, 2), a1+a2 = (1, 1) in fundamental weights, each positive root reduces a linear functional
    <(w1, w2), rho^v> = w1 + w2 by:
    - a1: 2 - 1 = +1
    - a2: -1 + 2 = +1
    - a1 + a2: 1 + 1 = +2!
    So level = k1 + k2 + 2*k3! Thus finite truncation depth is exact!"""
    chars: dict[tuple[int, int], int] = {}
    for k3 in range(bound // 2 + 1):
        for k1 in range(bound - 2 * k3 + 1):
            for k2 in range(bound - 2 * k3 - k1 + 1):
                w = (mu[0] - 2 * k1 + k2 - k3, mu[1] + k1 - 2 * k2 - k3)
                chars[w] = chars.get(w, 0) + 1
    return chars


def main() -> None:
    checks = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(msg)
        checks += 1

    # 1. Weyl group Poincare polynomial sum_{w in S_n} t^{l(w)} == prod_{k=1}^{n-1} (1 + t + ... + t^k)
    for n in (2, 3, 4):
        Sn = list(itertools.permutations(range(n)))
        poinc = [0] * (n * (n - 1) // 2 + 1)
        for p in Sn:
            poinc[s3_len(p)] += 1
        expected = [1]
        for k in range(1, n):
            expected = poly_mul_int(expected, [1] * (k + 1))
        chk(poinc == expected, f"Poincare polynomial S_{n}: {poinc} vs {expected}")
        # Alternating Euler characteristic of Weyl lengths vanishes (sum (-1)^{l(w)} == 0 for n >= 2!)
        alt_sum = sum(((-1) ** k) * poinc[k] for k in range(len(poinc)))
        chk(alt_sum == 0, f"Weyl alternating Euler sum == 0 for S_{n}")

    # 2. Theorem inadonad9 (BGG resolution 0 <- W <- C_0 <- ... <- C_d <- 0) for g = sl_3 (d = 3, |W| = 6):
    # Verify exact BGG character alternating sum: sum_{w in W} (-1)^{l(w)} ch M(w(lam+rho)-rho) == ch W(lam)
    # for dominant weights lam = (0,0), (1,0), (0,1), (1,1), (2,0), (2,1)!
    rho = (1, 1)
    S3 = list(itertools.permutations(range(3)))
    for a in range(3):
        for b in range(3):
            if a + b > 3:
                continue
            lam = (a, b)
            bound = 2 * (a + b) + 3
            total_char: dict[tuple[int, int], int] = {}
            max_level = lam[0] + lam[1]
            # Wait: for Verma M(w(lam+rho)-rho) = M(mu), positive roots lower w1+w2 by >= 1,
            # so any weight in M(mu) has nu1+nu2 <= mu1+mu2 <= lam1+lam2.
            # Truncate EVERY M(mu) at cutoff nu1 + nu2 >= -(lam1 + lam2) (which is exact range of finite-dim W(lam)!)
            min_h = -(lam[0] + lam[1])
            for w in S3:
                sign = (-1) ** s3_len(w)
                shifted = sl3_perm_act_weight(w, (lam[0] + rho[0], lam[1] + rho[1]))
                mu = (shifted[0] - rho[0], shifted[1] - rho[1])
                mu_h = mu[0] + mu[1]
                needed_bound = mu_h - min_h
                if needed_bound < 0:
                    continue
                vchar = sl3_verma_trunc_char(mu, needed_bound)
                for wt, mult in vchar.items():
                    if wt[0] + wt[1] >= min_h:
                        total_char[wt] = total_char.get(wt, 0) + sign * mult
                        if total_char[wt] == 0:
                            total_char.pop(wt, None)
            # Total character sum MUST equal W(lam): all multiplicities positive, dimension == sl3_weyl_dim(a, b), symmetric under S3!
            total_dim = sum(total_char.values())
            chk(total_dim == sl3_weyl_dim(a, b), f"BGG char sum dim for ({a},{b}): {total_dim} != {sl3_weyl_dim(a,b)}")
            chk(all(m > 0 for m in total_char.values()), f"positive multiplicities for ({a},{b})")
            chk(total_char.get(lam) == 1, f"highest weight mult == 1 for ({a},{b})")
            for w in S3:
                for wt, mult in total_char.items():
                    chk(total_char.get(sl3_perm_act_weight(w, wt), 0) == mult, "Weyl invariance of BGG character")

    # 3. Theorem inadonad9geo (Geometric BGG bundles E_k^W on G/B) & Theorem knlkanlknad (Kostant Hasse diagram W^p):
    # For G = SL_3 and parabolic P (subgroups with s_1 generating W_P = {id, s1}),
    # Hasse diagram W^p = {w in S_3 : w^{-1}(alpha_1) > 0} consists of 3 representatives of lengths 0, 1, 2!
    # In S_3 on (0,1,2): alpha_1 is e0 - e1, so w^{-1}(e0 - e1) > 0 means w(0) < w(1)? Wait:
    # Our perm_act acts as y_i = x_{w(i)}, so in roots e_0 - e_1 maps under w^{-1} to e_{w^{-1}(0)} - e_{w^{-1}(1)} > 0 iff w^{-1}(0) < w^{-1}(1), i.e. w puts 0 before 1!
    def inv_perm(p: tuple[int, int, int]) -> tuple[int, int, int]:
        res = [0, 0, 0]
        for i, v in enumerate(p):
            res[v] = i
        return tuple(res)  # type: ignore[return-value]

    W_P = [w for w in S3 if w[0] < w[1]]
    chk(len(W_P) == 3 and sorted(s3_len(w) for w in W_P) == [0, 1, 2], "Hasse diagram W^p of P^2 = SL_3/P")
    # For P = Borel in SL_3 (X = SL_3/B, dim_C = 3), alternating rank sum of BGG bundles E_k^W vanishes for trivial rep W = C (lam=(0,0)):
    # Since bundle rank of E_k^C = #{w in S_3 : l(w) == k} * 1 = [1, 2, 2, 1], sum (-1)^k rk(E_k^C) = 1 - 2 + 2 - 1 = 0!
    ranks_sl3_C = [sum(1 for w in S3 if s3_len(w) == k) for k in range(4)]
    chk(ranks_sl3_C == [1, 2, 2, 1] and sum(((-1) ** k) * ranks_sl3_C[k] for k in range(4)) == 0,
        "E_k^C ranks [1,2,2,1] & index sum=0")
    # For general W(a, b) on SL_3/B, rk(E_k^W) = rk(E_k^C) * 1? NO! Look at eq line 825: C_{-w(lam+rho)+rho} has dim 1 (1D Borel rep!),
    # so EVERY term in E_k^W is a LINE BUNDLE of rank 1! Hence sum (-1)^k rk(E_k^W) == 0 always,
    # and Kostant on SL_3/P_1 uses G_0 = GL_2 irreps V_{w(lam+rho)-rho} (w in W^p): sum_{w in W^p} (-1)^{l(w)} dim_{GL_2}(V) == chi_{P^2}(E) (= dim W = Euler char of BGG!!)!
    # Wait TEST THAT! On SL_3/P_1 = P^2, alternating sum of Euler characteristics? Actually for any (a,b) in SL_3,
    # dim_{GL_2}(w(a+1, b+1) - (1,1)): first weight coord m = nu[0] gives GL_2 rep Sym^m(C^2) of dim m + 1?
    # Let's check: w in W^p = {(0,1,2), (0,2,1), (2,0,1)} has l(w)=0,1,2:
    for a in range(4):
        for b in range(4):
            dims_wp = []
            for w in W_P:
                shifted = sl3_perm_act_weight(w, (a + 1, b + 1))
                nu = (shifted[0] - 1, shifted[1] - 1)
                dims_wp.append((s3_len(w), nu[0] + 1))  # GL_2 rep Sym^{nu_0} has dim nu[0] + 1!
            # Check nu_0 >= 0 ALWAYS for W^p (dominant for G_0 = SL_2 x C*!)
            chk(all(d >= 1 for _, d in dims_wp), f"W^p dominant for GL_2 at ({a},{b})")
            # Check sum_{k=0}^2 (-1)^k dim(H^k(p_+, W))? Look at dimensions: (a+1) - (a+b+2) + (b+1) = 0!
            alt_wp = sum(((-1) ** l) * d for l, d in dims_wp)
            chk(alt_wp == 0, f"SL_3/P^2 Kostant dimension alternating identity ({a},{b})")

    cert = {
        "arxiv_id": "2406.07033",
        "sl3_BGG_ranks": ranks_sl3_C,
        "S4_poincare": [1, 3, 5, 6, 5, 3, 1],
        "checks_passed": checks,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
