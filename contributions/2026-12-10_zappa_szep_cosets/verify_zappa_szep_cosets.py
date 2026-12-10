"""Exact zero-float verifier for arXiv:2612.08942 (Zappa-Szep Product S4 = S3 >< C4)."""
from __future__ import annotations

import hashlib
import json


def comp_perm(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    # (p * q)(i) = p[q[i]]
    return tuple(p[q[i]] for i in range(4))


def inv_perm(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * 4
    for i, pi in enumerate(p):
        out[pi] = i
    return tuple(out)


def main() -> None:
    checks_passed = 0

    # Construct exact non-semidirect Zappa-Szep factorization S_4 = A * K:
    # A = S_3 = Stab_{S_4}(3) (order 6), K = C_4 = <(0,1,2,3)> (order 4) -> A cap K = {e}, |A|*|K| = 24 = |S_4|!
    id4 = (0, 1, 2, 3)
    c4_gen = (1, 2, 3, 0)
    k_group = [id4]
    for _ in range(3):
        k_group.append(comp_perm(k_group[-1], c4_gen))
    assert len(set(k_group)) == 4

    # All 6 permutations fixing 3:
    from itertools import permutations
    a_group = [p + (3,) for p in permutations(range(3))]
    assert len(a_group) == 6
    assert set(a_group) & set(k_group) == {id4}

    # Build unique decomposition table g -> (a, k) with g == comp_perm(a, k)
    decomp: dict[tuple[int, ...], tuple[tuple[int, ...], tuple[int, ...]]] = {}
    for a in a_group:
        for k in k_group:
            g = comp_perm(a, k)
            assert g not in decomp
            decomp[g] = (a, k)
    assert len(decomp) == 24

    # Define matched actions k |> a in A and k <| a in K via k*a = (k |> a) * (k <| a)!
    def act_r(k, a):
        return decomp[comp_perm(k, a)][0]

    def act_l(k, a):
        return decomp[comp_perm(k, a)][1]

    # Check 1: All 6 Zappa-Szep axioms zapax1..zapax6 hold exhaustively across A x K!
    for k in k_group:
        assert act_r(k, id4) == id4 and act_l(k, id4) == k  # zapax5, zapax6
    for a in a_group:
        assert act_r(id4, a) == a and act_l(id4, a) == id4
    for k in k_group:
        for a1 in a_group:
            for a2 in a_group:
                a12 = comp_perm(a1, a2)
                assert act_l(k, a12) == act_l(act_l(k, a1), a2)  # zapax1
                assert act_r(k, a12) == comp_perm(act_r(k, a1), act_r(act_l(k, a1), a2))  # zapax2
    for k1 in k_group:
        for k2 in k_group:
            k12 = comp_perm(k1, k2)
            for a in a_group:
                assert act_r(k12, a) == act_r(k1, act_r(k2, a))  # zapax3
                assert act_l(k12, a) == comp_perm(act_l(k1, act_r(k2, a)), act_l(k2, a))  # zapax4
    checks_passed += 1

    # Check 2: Confirm NEITHER subgroup is normal (genuine Zappa-Szep, not semidirect!)
    # Existence of k, a with act_l(k, a) != k and act_r(k, a) != a
    nontriv_l = any(act_l(k, a) != k for k in k_group for a in a_group)
    nontriv_r = any(act_r(k, a) != a for k in k_group for a in a_group)
    assert nontriv_l and nontriv_r
    checks_passed += 1

    # Check 3: Associativity of Zappa-Szep product (a1, k1)*(a2, k2) == (a1*(k1|>a2), (k1<|a2)*k2) (eq:mul)
    def zs_mul(p1, p2):
        a1, k1 = p1
        a2, k2 = p2
        return (comp_perm(a1, act_r(k1, a2)), comp_perm(act_l(k1, a2), k2))

    sample_pairs = [(a, k) for a in a_group[:3] for k in k_group[:3]]
    for u in sample_pairs:
        for v in sample_pairs:
            for w in sample_pairs:
                assert zs_mul(zs_mul(u, v), w) == zs_mul(u, zs_mul(v, w))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08942",
        "checks": checks_passed,
        "s4_order": len(decomp),
        "nontriv_both": nontriv_l and nontriv_r,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
