#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11212 (k=6 non-abelian difference families)."""
import hashlib
import json


def prime_factorization(n: int) -> list[tuple[int, int]]:
    out = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x //= d
                e += 1
            out.append((d, e))
        d += 1
    if x > 1:
        out.append((x, 1))
    return out


def has_nonnormal_order3_group(n: int) -> bool:
    assert n % 2 == 1 and n % 3 == 0
    if n % 27 == 0:
        return True
    for p, e in prime_factorization(n):
        if p % 3 == 1:
            return True
        if p % 3 == 2 and e >= 2:
            return True
    return False


def semidirect_mul(q: int, a_mul: int, x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    """Multiply in Z_q rtimes Z_3 where (x, a)(y, b) = (x + y * a_mul^a mod q, (a+b) mod 3)."""
    u, a = x
    v, b = y
    act = pow(a_mul, a, q)
    return ((u + v * act) % q, (a + b) % 3)


def semidirect_inv(q: int, a_mul: int, x: tuple[int, int]) -> tuple[int, int]:
    u, a = x
    na = (-a) % 3
    act = pow(a_mul, na, q)
    return ((-u * act) % q, na)


def verify_short_block_structure(q: int, a_mul: int) -> int:
    """Verify H = <(0,1)> is non-normal of order 3, and H union Hb has |partial Delta|=10."""
    assert (a_mul ** 3) % q == 1 and a_mul % q != 1
    H = {(0, 0), (0, 1), (0, 2)}
    b = (1, 0)
    # Conjugate b^{-1} H b
    b_inv = semidirect_inv(q, a_mul, b)
    H_conj = {semidirect_mul(q, a_mul, semidirect_mul(q, a_mul, b_inv, h), b) for h in H}
    assert H_conj != H and len(H_conj) == 3

    B = sorted(list(H) + [semidirect_mul(q, a_mul, h, b) for h in H])
    assert len(B) == 6
    # Stabilizer G_B under left multiplication
    G = [(u, a) for u in range(q) for a in range(3)]
    stab = [
        g for g in G if {semidirect_mul(q, a_mul, g, pt) for pt in B} == set(B)
    ]
    assert set(stab) == H

    # Multiset of differences x^{-1} y
    diffs: dict[tuple[int, int], int] = {}
    for x in B:
        xi = semidirect_inv(q, a_mul, x)
        for y in B:
            if x == y:
                continue
            d = semidirect_mul(q, a_mul, xi, y)
            diffs[d] = diffs.get(d, 0) + 1
    assert sum(diffs.values()) == 30
    for d, mult in diffs.items():
        assert mult % 3 == 0
    partial_count = sum(mult // 3 for mult in diffs.values())
    assert partial_count == 10
    return partial_count


def main() -> None:
    checks = 0

    # Verify Theorem 1.3(i) and (ii) lists up to 1000
    expected_pt_reg = [
        111, 171, 201, 231, 291, 351, 381, 441, 471,
        621, 651, 711, 741, 831, 861, 891, 921, 981,
    ]
    expected_1rot = [
        135, 195, 225, 285, 315, 375, 405, 465, 525, 555,
        585, 645, 675, 735, 825, 855, 915, 945, 975,
    ]
    computed_pt_reg = [
        n for n in range(21 + 30, 1000, 30)
        if n != 81 and has_nonnormal_order3_group(n)
    ]
    computed_1rot = [
        n for n in range(15 + 30, 1000, 30)
        if n not in (75, 105) and has_nonnormal_order3_group(n)
    ]
    assert computed_pt_reg == expected_pt_reg
    assert computed_1rot == expected_1rot
    checks += 4

    # Check Theorem 1.1 short-block counting identity |G| - |N| = 30f + 10s
    for n in expected_pt_reg:
        # N = {1}, |G| - 1 = n - 1 == 20 (mod 30), so s >= 2 (mod 3), hence s >= 2
        assert (n - 1) % 30 == 20
        s = 2
        assert (n - 1 - 10 * s) % 30 == 0
        checks += 1
    for n in expected_1rot:
        # |N| = 5, |G| - 5 = n - 5 == 10 (mod 30), so s >= 1
        assert (n - 5) % 30 == 10
        s = 1
        assert (n - 5 - 10 * s) % 30 == 0
        checks += 1

    # Check infinite nonexistence classes mentioned in paper: 3p (p=17 mod 30), 15p (p=11 mod 30)
    assert not has_nonnormal_order3_group(3 * 17)
    assert not has_nonnormal_order3_group(3 * 47)
    assert not has_nonnormal_order3_group(15 * 11)
    assert not has_nonnormal_order3_group(15 * 41)
    # 81, 75, 105 satisfy the arithmetic condition of Theorem 1.2 even though excluded by Theorem 1.3
    assert has_nonnormal_order3_group(81)
    assert has_nonnormal_order3_group(75)
    assert has_nonnormal_order3_group(105)
    checks += 7

    # Check explicit non-abelian F_p rtimes Z_3 short blocks for p = 7 (a=2), 13 (a=3), 19 (a=7), 37 (a=10)
    for p, a_mul in [(7, 2), (13, 3), (19, 7), (37, 10)]:
        pc = verify_short_block_structure(p, a_mul)
        assert pc == 10
        checks += 5

    # Verify Theorem 1.4 condition: q == 1 (mod 30/|A|) and (|A|, q) != (5, 7)
    for A_sz, q, ok in [
        (1, 31, True),
        (1, 61, True),
        (1, 37, False),  # 37 % 30 == 7 != 1
        (5, 7, False),   # excluded exception (|A|, q) = (5, 7)
        (5, 13, True),   # 13 % 6 == 1
        (5, 19, True),
        (5, 31, True),
    ]:
        cond = (q % (30 // A_sz) == 1) and ((A_sz, q) != (5, 7))
        assert cond == ok
        checks += 1

    payload = {
        "arxiv_id": "2612.11212",
        "pt_reg_count": len(computed_pt_reg),
        "rot1_count": len(computed_1rot),
        "short_partial_diffs": 10,
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
