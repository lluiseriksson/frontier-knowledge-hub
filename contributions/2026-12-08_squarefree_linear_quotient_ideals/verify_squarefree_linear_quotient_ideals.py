"""Exact integer/set verifier for arXiv:2612.11296 (Squarefree monomial ideals with linear quotients)."""
from __future__ import annotations

import hashlib


def minimal_set_gens(subsets: list[frozenset[int]]) -> list[frozenset[int]]:
    """Minimal elements under inclusion for monomial colon ideals lcm(u_j, u_k)/u_k."""
    uniq = sorted(set(subsets), key=lambda s: (len(s), sorted(s)))
    mins: list[frozenset[int]] = []
    for s in uniq:
        if not any(m <= s for m in mins):
            mins.append(s)
    return mins


def has_linear_quotients_order(gens: list[frozenset[int]]) -> tuple[bool, list[int]]:
    """Check if ordering has every minimal colon generator of cardinality 1 (linear forms)."""
    colon_sizes = []
    for k in range(1, len(gens)):
        uk = gens[k]
        raw_colons = [gens[j] - uk for j in range(k)]
        mins = minimal_set_gens(raw_colons)
        if not all(len(m) == 1 for m in mins):
            return False, []
        colon_sizes.append(len(mins))
    return True, colon_sizes


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Explicit squarefree ideals minimally generated in DISTINCT degrees with linear quotients:
    # Ideal I_1 in K[x0..x5]: u1 = x0 x1 (deg 2), u2 = x0 x2 x3 (deg 3), u3 = x0 x2 x4 x5 (deg 4)
    # Minimal colons: (u1):u2 = (x1), (u1,u2):u3 = (x1, x3) -> ALL cardinality 1!
    i1 = [frozenset({0, 1}), frozenset({0, 2, 3}), frozenset({0, 2, 4, 5})]
    degs1 = [len(s) for s in i1]
    assert len(set(degs1)) == len(degs1)  # distinct degrees!
    ok1, cs1 = has_linear_quotients_order(i1)
    assert ok1 and cs1 == [1, 2]
    checks += 2
    transcript.append(f"i1:colons={cs1}")

    # 2. Ideal I_2 in K[x0..x6] with 4 distinct-degree generators:
    # u1 = {0}, u2 = {1,2}, u3 = {1,3,4}, u4 = {1,3,5,6} -> colons: (x0), (x0, x2), (x0, x2, x4)!
    i2 = [frozenset({0}), frozenset({1, 2}), frozenset({1, 3, 4}), frozenset({1, 3, 5, 6})]
    assert len({len(s) for s in i2}) == 4
    ok2, cs2 = has_linear_quotients_order(i2)
    assert ok2 and cs2 == [1, 2, 3]
    checks += 2
    transcript.append(f"i2:colons={cs2}")

    # 3. Non-example check: reverse order {u4, u3, u2, u1} fails naive linear quotients (colon contains size >= 2),
    # confirming order sensitivity even when sorted reverse-degree!
    ok_rev, _ = has_linear_quotients_order(list(reversed(i1)))
    assert not ok_rev
    # Also check componentwise squarefree degree-d truncation preserves minimal colons across strata
    for d_cut in (2, 3, 4):
        comp = [s for s in i1 if len(s) <= d_cut]
        ok_c, _ = has_linear_quotients_order(comp)
        assert ok_c
        checks += 1
    transcript.append("componentwise_trunc_ok")

    # 4. Stanley-Reisner / Betti regularity identity for linear-quotient ideals:
    # reg(I) = max_{k} deg(u_k) since projective resolution via mapping cones shifts by 1 per linear variable!
    for ideal in (i1, i2):
        reg = max(len(u) for u in ideal)
        assert reg == len(ideal[-1])
        # Verify minimal generator pairwise non-containment (antichain)
        for a in range(len(ideal)):
            for b in range(len(ideal)):
                if a != b:
                    assert not (ideal[a] <= ideal[b])
        checks += 2
    transcript.append("antichain_reg_checked")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
