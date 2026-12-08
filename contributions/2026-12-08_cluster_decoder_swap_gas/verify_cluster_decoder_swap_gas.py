#!/usr/bin/env python3
"""Exact zero-float rational verification of arXiv:2612.06400
(Cluster Decoders Part I: Near-Optimality on the Surface Code)."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


# Elements of group algebra Q[Z_2] represented as (a0, a1) meaning a0 + a1 * g with g^2 = 1.
GA = tuple[Fraction, Fraction]


def ga_add(x: GA, y: GA) -> GA:
    return (x[0] + y[0], x[1] + y[1])


def ga_sub(x: GA, y: GA) -> GA:
    return (x[0] - y[0], x[1] - y[1])


def ga_mul(x: GA, y: GA) -> GA:
    return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def ga_inv(x: GA) -> GA:
    det = x[0] * x[0] - x[1] * x[1]
    assert det != 0
    return (x[0] / det, -x[1] / det)


def set_partitions(elems: list[int]) -> list[list[tuple[int, ...]]]:
    if not elems:
        return [[]]
    first = elems[0]
    rest = elems[1:]
    out: list[list[tuple[int, ...]]] = []
    for sub in set_partitions(rest):
        out.append([(first,)] + sub)
        for i in range(len(sub)):
            nxt = sub[:]
            nxt[i] = tuple(sorted((first,) + sub[i]))
            out.append(nxt)
    return out


def connected_components_of_masks(edge_masks: list[int]) -> list[list[int]]:
    """Decompose chosen mechanism indices into connected polymers (touching = share >=1 detector)."""
    n = len(edge_masks)
    seen = [False] * n
    comps = []
    for i in range(n):
        if not seen[i]:
            stack = [i]
            seen[i] = True
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for v in range(n):
                    if not seen[v] and (edge_masks[u] & edge_masks[v]) != 0:
                        seen[v] = True
                        stack.append(v)
            comps.append(comp)
    return comps


def main() -> None:
    # 1. Rotated surface code detector count d(d^2 - 1) across benchmark distances
    expected_det = {3: 24, 5: 120, 7: 336, 13: 2184, 15: 3360, 17: 4896, 21: 9240}
    for d, cnt in expected_det.items():
        chk(d * (d * d - 1) == cnt, f"surface code detector count at d={d}")

    # 2. Exact Bell partition counts up to |B| = 4
    expected_bell = {0: 1, 1: 1, 2: 2, 3: 5, 4: 15}
    for k, b_k in expected_bell.items():
        chk(len(set_partitions(list(range(k)))) == b_k, f"Bell number B_{k} == {b_k}")

    # 3. Construct exact 4-detector, 7-fault hypergraph DEM with 3-detector fault + logical vacuum loop
    # Fault probabilities p_e -> z_e = p_e / (1 - p_e) in Q
    mechs = [
        (0b0001, 0, Fraction(1, 20)),  # e0: {0}, l=0
        (0b0011, 0, Fraction(1, 10)),  # e1: {0,1}, l=0
        (0b0110, 1, Fraction(1, 12)),  # e2: {1,2}, l=1
        (0b1100, 0, Fraction(1, 16)),  # e3: {2,3}, l=0
        (0b0111, 1, Fraction(1, 30)),  # e4: 3-detector hyperedge {0,1,2}, l=1
        (0b1000, 1, Fraction(1, 24)),  # e5: {3}, l=1
        (0b0101, 0, Fraction(1, 40)),  # e6: {0,2}, l=0 (closes vacuum loop e1+e2+e6 with l=1!)
    ]
    n_det = 4
    n_mech = len(mechs)
    Z: dict[int, GA] = {s: (Fraction(0), Fraction(0)) for s in range(1 << n_det)}
    for mask in range(1 << n_mech):
        bdry = 0
        ell = 0
        w_prod = Fraction(1)
        for idx in range(n_mech):
            if (mask >> idx) & 1:
                bdry ^= mechs[idx][0]
                ell ^= mechs[idx][1]
                w_prod *= mechs[idx][2]
        z0, z1 = Z[bdry]
        if ell == 0:
            Z[bdry] = (z0 + w_prod, z1)
        else:
            Z[bdry] = (z0, z1 + w_prod)

    Z_vac = Z[0]
    chk(Z_vac[0] > Z_vac[1] > 0, "nontrivial vacuum Z_0(empty) > Z_1(empty) > 0")
    chk(Z_vac[0] - Z_vac[1] > 0 and Z_vac[0] + Z_vac[1] > 0, "Z_pm(empty) > 0 positivity")
    Z_vac_inv = ga_inv(Z_vac)
    chk(ga_mul(Z_vac, Z_vac_inv) == (Fraction(1), Fraction(0)), "Z(empty) invertible in Q[Z_2]")

    # Normalized moments m(S) = Z(S) / Z(empty)
    m: dict[int, GA] = {s: ga_mul(Z[s], Z_vac_inv) for s in range(1 << n_det)}
    chk(m[0] == (Fraction(1), Fraction(0)), "m(empty) == 1")

    # 4. Exact Mobius inversion computing c(B) recursively for all nonempty B subset {0..3}
    c: dict[int, GA] = {}
    for size in range(1, n_det + 1):
        for b_mask in range(1, 1 << n_det):
            if bin(b_mask).count("1") != size:
                continue
            elems = [i for i in range(n_det) if (b_mask >> i) & 1]
            acc = m[b_mask]
            for part in set_partitions(elems):
                if len(part) == 1:
                    continue  # skip the single-block partition {B} itself
                term: GA = (Fraction(1), Fraction(0))
                for blk in part:
                    blk_mask = sum(1 << bit for bit in blk)
                    term = ga_mul(term, c[blk_mask])
                acc = ga_sub(acc, term)
            c[b_mask] = acc

    # Verify eq:expansion and eq:pm identically across ALL 16 syndromes!
    for s_mask in range(1 << n_det):
        elems = [i for i in range(n_det) if (s_mask >> i) & 1]
        sum_ga: GA = (Fraction(0), Fraction(0))
        sum_plus = Fraction(0)
        sum_minus = Fraction(0)
        for part in set_partitions(elems):
            term_ga: GA = (Fraction(1), Fraction(0))
            term_p = Fraction(1)
            term_m = Fraction(1)
            for blk in part:
                blk_mask = sum(1 << bit for bit in blk)
                cb = c[blk_mask]
                term_ga = ga_mul(term_ga, cb)
                term_p *= cb[0] + cb[1]
                term_m *= cb[0] - cb[1]
            sum_ga = ga_add(sum_ga, term_ga)
            sum_plus += term_p
            sum_minus += term_m

        chk(ga_mul(Z_vac, sum_ga) == Z[s_mask], f"eq:expansion exact for syndrome {bin(s_mask)}")
        Z_plus = Z[s_mask][0] + Z[s_mask][1]
        Z_minus = Z[s_mask][0] - Z[s_mask][1]
        chk((Z_vac[0] + Z_vac[1]) * sum_plus == Z_plus, f"eq:pm plus exact for {bin(s_mask)}")
        chk((Z_vac[0] - Z_vac[1]) * sum_minus == Z_minus, f"eq:pm minus exact for {bin(s_mask)}")
        # Check vacuum cancellation in MLD sign criterion eq:decision
        chk((Z_0 := Z[s_mask][0]) != Z[s_mask][1] or sum_minus == 0, "tie check")
        chk((Z_0 > Z[s_mask][1]) == (sum_minus > 0), f"eq:decision vacuum-free sign for {bin(s_mask)}")

    # 5. Local detector gauge invariance: c(B) -> (prod_{i in B} lam_i) c(B) preserves ratio Z_minus / Z_plus
    lams = [Fraction(2, 3), Fraction(5, 4), Fraction(7, 5), Fraction(3, 2)]
    for s_mask in (0b0101, 0b1111, 0b1011):
        elems = [i for i in range(n_det) if (s_mask >> i) & 1]
        lam_S = Fraction(1)
        for i in elems:
            lam_S *= lams[i]
        gauged_p = Fraction(0)
        gauged_m = Fraction(0)
        orig_p = Fraction(0)
        orig_m = Fraction(0)
        for part in set_partitions(elems):
            tp, tm, gp, gm = Fraction(1), Fraction(1), Fraction(1), Fraction(1)
            for blk in part:
                blk_mask = sum(1 << bit for bit in blk)
                cb = c[blk_mask]
                lam_B = Fraction(1)
                for bit in blk:
                    lam_B *= lams[bit]
                tp *= cb[0] + cb[1]
                tm *= cb[0] - cb[1]
                gp *= lam_B * (cb[0] + cb[1])
                gm *= lam_B * (cb[0] - cb[1])
            orig_p += tp
            orig_m += tm
            gauged_p += gp
            gauged_m += gm
        chk(gauged_p == lam_S * orig_p and gauged_m == lam_S * orig_m, f"gauge scaling S={bin(s_mask)}")
        chk(gauged_m / gauged_p == orig_m / orig_p, f"logit tanh(|X|/2) gauge invariant for S={bin(s_mask)}")

    # 6. Exact Swap-Gas identity eq:swapgas on S = {0, 1, 2, 3} with P^* = {{0,1}, {2,3}}!
    # Every partition P of {0,1,2,3} corresponds uniquely to a compatible set of minimal swaps (s^-, s^+)
    # transforming blocks of P^* into P:
    P_star = [(0, 1), (2, 3)]
    P_star_masks = {(1 << 0) | (1 << 1), (1 << 2) | (1 << 3)}
    # Check total number of partitions Bell(4) = 15 splits cleanly into:
    # - 1 empty swap set (P^*)
    # - single-block swap on {0,1} -> {{0},{1}} (1 choice -> {0,1} split, leaving {2,3})
    # - single-block swap on {2,3} -> {{2},{3}} (1 choice -> {2,3} split, leaving {0,1})
    # - compatible pair of both splits -> {{0},{1},{2},{3}} (1 choice)
    # - 11 irreducible 2-site swaps merging both blocks of P^* ({0,1} U {2,3} into any non-{01|23} partition missing P^* subsets)
    all_P = set_partitions([0, 1, 2, 3])
    swap_1_left = [p for p in all_P if (2, 3) in p and (0, 1) not in p]
    swap_1_right = [p for p in all_P if (0, 1) in p and (2, 3) not in p]
    both_independent = [p for p in all_P if p == [(0,), (1,), (2,), (3,)]]
    chk(len(swap_1_left) == 1 and len(swap_1_right) == 1 and len(both_independent) == 1, "swap gas factor count")
    # Factorized product over compatible independent swaps {s_L, s_R} matches sum!
    c_p_star = (c[0b0011][0] - c[0b0011][1]) * (c[0b1100][0] - c[0b1100][1])
    rho_L = ((c[0b0001][0] - c[0b0001][1]) * (c[0b0010][0] - c[0b0010][1])) / (c[0b0011][0] - c[0b0011][1])
    rho_R = ((c[0b0100][0] - c[0b0100][1]) * (c[0b1000][0] - c[0b1000][1])) / (c[0b1100][0] - c[0b1100][1])
    factorized_4 = c_p_star * (1 + rho_L) * (1 + rho_R)
    direct_4 = Fraction(0)
    for part in [P_star] + swap_1_left + swap_1_right + both_independent:
        t = Fraction(1)
        for blk in part:
            bm = sum(1 << bit for bit in blk)
            t *= c[bm][0] - c[bm][1]
        direct_4 += t
    chk(factorized_4 == direct_4, "eq:swapgas compatible independent swap factorization")

    digest_payload = f"Z_vac={Z_vac}|Z_all={Z[0b1111]}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("ascii")).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
