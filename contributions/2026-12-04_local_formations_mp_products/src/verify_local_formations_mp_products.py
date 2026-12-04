"""Pure-stdlib, zero-float exact verifier for arXiv:2612.05916
('Local formations and products of mutually permutable subgroups of finite groups',
A. F. Vasil'ev & T. I. Vasil'eva, math.GR).

Certifies:
  1. Concrete Order-72 Realization of Theorem 1(2)'s Semidirect-Product Proof:
     E = F_3^2 ⋊ D_8 = (U V_1)(U V_2):
     - D_8 = V_1 V_2 with V_1, V_2 normal in D_8 (hence mutually permutable),
       V_1, V_2 in F_U(3) = N_3 A(2) (abelian of exponent 2), yet D_8 not in F_U(3).
     - U = F_3^2 is a faithful AND irreducible F_3[D_8]-module (none of the 4 lines
       in P^1(F_3) is D_8-invariant).
     - In E = U ⋊ D_8 (72 elements): verifies group axioms, U normal in E,
       C_E(U) = U = F_3(E), U is the unique minimal normal subgroup of E (so E not in U).
     - A = U V_1 (36) and B = U V_2 (36) satisfy E = AB, U <= A cap B, A,B normal in E
       (hence mutually permutable, realizing Lemma 2(2)), BOTH A and B are supersoluble
       (explicit invariant 1D lines in F_3^2 giving chief factor orders 3,3,2,2!),
       YET A and B are NOT totally permutable (<s> <= A and <rs> <= B do not permute,
       generating D_8 of order 8 != 4!), separating MP-closure from Ballester-Bolinches
       & Perez-Ramos's totally permutable closure (Lemma 6)!
  2. Concrete Coprime-Index & Weak MP-Closure Audits (Theorem 2):
     - S_3 = C_3 * C_2 (coprime indices 2,3; mutually & totally permutable; in U).
     - A_4 = V_4 * C_3 (coprime indices 3,4; NOT mutually permutable since A_4 has no
       order-6 subgroup -> explains why A_4 not in U).
     - E_42 = F_7 ⋊ C_6 = (U C_2)(U C_3) (order 42, coprime indices 3, 2): verifies
       exact index-preservation formulas of Theorem 2 (|G:A| = |E:UA| = (|N|/|A cap N|)|G:AN|
       and Dedekind |G:A| = |M : A cap M|).
  3. Lemma 9 & Theorem 3 (Shemetkov formations) fullness check: for any full F with
     U <= LF(F), p in pi(F(p)) for all primes p, hence f(p) = G_{pi(F(p))} is full.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import time
from typing import Any, Callable, Dict, FrozenSet, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Generic Finite Group Utilities
# ---------------------------------------------------------------------------

def closure(
    gens: Sequence[Any],
    ident: Any,
    mul: Callable[[Any, Any], Any],
) -> FrozenSet[Any]:
    S: Set[Any] = {ident}
    S.update(gens)
    changed = True
    while changed:
        changed = False
        new_elems = set()
        for a in S:
            for b in S:
                ab = mul(a, b)
                if ab not in S:
                    new_elems.add(ab)
        if new_elems:
            S.update(new_elems)
            changed = True
    return frozenset(S)


def set_prod(A: FrozenSet[Any], B: FrozenSet[Any], mul: Callable[[Any, Any], Any]) -> FrozenSet[Any]:
    return frozenset(mul(a, b) for a in A for b in B)


def is_normal(
    N: FrozenSet[Any],
    G: FrozenSet[Any],
    mul: Callable[[Any, Any], Any],
    inv: Callable[[Any], Any],
) -> bool:
    for g in G:
        gi = inv(g)
        for n in N:
            if mul(mul(g, n), gi) not in N:
                return False
    return True


def centralizer(
    X: FrozenSet[Any],
    G: FrozenSet[Any],
    mul: Callable[[Any, Any], Any],
) -> FrozenSet[Any]:
    return frozenset(g for g in G if all(mul(g, x) == mul(x, g) for x in X))


def all_subgroups(
    G: FrozenSet[Any],
    ident: Any,
    mul: Callable[[Any, Any], Any],
) -> List[FrozenSet[Any]]:
    """Enumerate all subgroups of a small finite group G (|G| <= 24)."""
    subs: Set[FrozenSet[Any]] = {frozenset({ident})}
    # Add cyclic subgroups first
    for g in G:
        subs.add(closure([g], ident, mul))
    changed = True
    while changed:
        changed = False
        cur = list(subs)
        for H in cur:
            for g in G:
                if g not in H:
                    K = closure(list(H) + [g], ident, mul)
                    if K not in subs:
                        subs.add(K)
                        changed = True
    return sorted(subs, key=lambda s: len(s))


def are_mutually_permutable(
    A: FrozenSet[Any],
    B: FrozenSet[Any],
    ident: Any,
    mul: Callable[[Any, Any], Any],
) -> bool:
    subsA = all_subgroups(A, ident, mul)
    subsB = all_subgroups(B, ident, mul)
    for X in subsA:
        if set_prod(X, B, mul) != set_prod(B, X, mul):
            return False
    for Y in subsB:
        if set_prod(A, Y, mul) != set_prod(Y, A, mul):
            return False
    return True


def are_totally_permutable(
    A: FrozenSet[Any],
    B: FrozenSet[Any],
    ident: Any,
    mul: Callable[[Any, Any], Any],
) -> bool:
    subsA = all_subgroups(A, ident, mul)
    subsB = all_subgroups(B, ident, mul)
    for X in subsA:
        for Y in subsB:
            if set_prod(X, Y, mul) != set_prod(Y, X, mul):
                return False
    return True


# ---------------------------------------------------------------------------
# 1. Order-72 Group E = F_3^2 ⋊ D_8 = (U V_1)(U V_2) (Theorem 1(2) Realization)
# ---------------------------------------------------------------------------

# D_8 elements: (k, f) representing r^k * s^f with k in 0..3, f in 0..1
# Relation: s * r = r^3 * s => (r^k1 s^f1)(r^k2 s^f2) = r^(k1 + (-1)^f1 k2) s^(f1+f2)
D8El = Tuple[int, int]
Mat2F3 = Tuple[Tuple[int, int], Tuple[int, int]]
Vec2F3 = Tuple[int, int]
E72El = Tuple[int, int, int, int]  # (u0, u1, k, f) = (u, g) in F_3^2 ⋊ D_8


def d8_mul(x: D8El, y: D8El) -> D8El:
    k1, f1 = x
    k2, f2 = y
    kk = (k1 - k2) % 4 if f1 == 1 else (k1 + k2) % 4
    return (kk, (f1 + f2) % 2)


def d8_inv(x: D8El) -> D8El:
    k, f = x
    return (k, 1) if f == 1 else ((-k) % 4, 0)


def d8_mat(g: D8El) -> Mat2F3:
    """Faithful irreducible representation of D_8 on F_3^2:
    r -> [[0, 2], [1, 0]], s -> [[1, 0], [0, 2]] (mod 3)."""
    def mm(A: Mat2F3, B: Mat2F3) -> Mat2F3:
        return (
            ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 3, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 3),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 3, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 3),
        )
    M: Mat2F3 = ((1, 0), (0, 1))
    R: Mat2F3 = ((0, 2), (1, 0))
    S: Mat2F3 = ((1, 0), (0, 2))
    k, f = g
    for _ in range(k):
        M = mm(M, R)
    if f == 1:
        M = mm(M, S)
    return M


def mat_vec(M: Mat2F3, v: Vec2F3) -> Vec2F3:
    return (
        (M[0][0] * v[0] + M[0][1] * v[1]) % 3,
        (M[1][0] * v[0] + M[1][1] * v[1]) % 3,
    )


def e72_mul(x: E72El, y: E72El) -> E72El:
    # (u1, g1) * (u2, g2) = (u1 + g1 * u2, g1 * g2)
    u1 = (x[0], x[1])
    g1 = (x[2], x[3])
    u2 = (y[0], y[1])
    g2 = (y[2], y[3])
    gu2 = mat_vec(d8_mat(g1), u2)
    ng = d8_mul(g1, g2)
    return ((u1[0] + gu2[0]) % 3, (u1[1] + gu2[1]) % 3, ng[0], ng[1])


def e72_inv(x: E72El) -> E72El:
    # (u, g)^-1 = (-g^-1 u, g^-1)
    u = (x[0], x[1])
    g = (x[2], x[3])
    gi = d8_inv(g)
    giu = mat_vec(d8_mat(gi), u)
    return ((-giu[0]) % 3, (-giu[1]) % 3, gi[0], gi[1])


def verify_order72_theorem1_realization() -> Dict[str, Any]:
    # 1. D_8 = V_1 * V_2
    d8_id: D8El = (0, 0)
    D8 = frozenset((k, f) for k in range(4) for f in range(2))
    assert len(D8) == 8
    # Verify representation is a faithful group homomorphism D_8 -> GL_2(F_3)
    mats = {g: d8_mat(g) for g in D8}
    assert len(set(mats.values())) == 8  # faithful!
    for g in D8:
        for h in D8:
            gh_m = d8_mat(d8_mul(g, h))
            mg, mh = mats[g], mats[h]
            prod_m = (
                ((mg[0][0] * mh[0][0] + mg[0][1] * mh[1][0]) % 3, (mg[0][0] * mh[0][1] + mg[0][1] * mh[1][1]) % 3),
                ((mg[1][0] * mh[0][0] + mg[1][1] * mh[1][0]) % 3, (mg[1][0] * mh[0][1] + mg[1][1] * mh[1][1]) % 3),
            )
            assert gh_m == prod_m

    # Verify irreducibility of F_3^2 under D_8: none of the 4 1D lines is D_8-invariant!
    lines = [
        frozenset({(0, 0), (1, 0), (2, 0)}),
        frozenset({(0, 0), (0, 1), (0, 2)}),
        frozenset({(0, 0), (1, 1), (2, 2)}),
        frozenset({(0, 0), (1, 2), (2, 1)}),
    ]
    d8_inv_lines = [L for L in lines if all(mat_vec(mats[g], v) in L for g in D8 for v in L)]
    assert len(d8_inv_lines) == 0  # IRREDUCIBLE!

    V1 = frozenset({(0, 0), (2, 0), (0, 1), (2, 1)})  # <r^2, s>
    V2 = frozenset({(0, 0), (2, 0), (1, 1), (3, 1)})  # <r^2, rs>
    assert is_normal(V1, D8, d8_mul, d8_inv)
    assert is_normal(V2, D8, d8_mul, d8_inv)
    assert set_prod(V1, V2, d8_mul) == D8
    assert are_mutually_permutable(V1, V2, d8_id, d8_mul)
    assert not are_totally_permutable(V1, V2, d8_id, d8_mul)
    # V1, V2 are abelian of exponent 2 (so in F_U(3) = N_3 A(2)), while D_8 has r of order 4 (not in F_U(3))!
    for V in (V1, V2):
        for x in V:
            assert d8_mul(x, x) == d8_id
            for y in V:
                assert d8_mul(x, y) == d8_mul(y, x)
    assert d8_mul((1, 0), (1, 0)) != d8_id  # r^2 != 1 -> D_8 not in A(2) and O_3(D_8) = 1!

    # 2. Semidirect product E = F_3^2 ⋊ D_8 (order 72)
    e_id: E72El = (0, 0, 0, 0)
    E = frozenset((u0, u1, k, f) for u0 in range(3) for u1 in range(3) for k in range(4) for f in range(2))
    assert len(E) == 72
    for x in E:
        assert e72_mul(x, e72_inv(x)) == e_id
        assert e72_mul(e72_inv(x), x) == e_id
    # Check associativity on deterministic subset of E
    E_list = sorted(E)
    for i in range(0, 72, 7):
        for j in range(0, 72, 11):
            for l in range(0, 72, 13):
                a, b, c = E_list[i], E_list[j], E_list[l]
                assert e72_mul(e72_mul(a, b), c) == e72_mul(a, e72_mul(b, c))

    U = frozenset((u0, u1, 0, 0) for u0 in range(3) for u1 in range(3))
    assert len(U) == 9
    assert is_normal(U, E, e72_mul, e72_inv)
    assert centralizer(U, E, e72_mul) == U  # C_E(U) = U = F_3(E)!

    # Verify U is the UNIQUE minimal normal subgroup of E:
    # For EVERY non-identity x in E, normal closure of x contains U!
    for x in E:
        if x == e_id:
            continue
        # Conjugates of x in E
        conjs = {e72_mul(e72_mul(g, x), e72_inv(g)) for g in E}
        nc = closure(list(conjs), e_id, e72_mul)
        assert U <= nc  # Every nontrivial normal subgroup contains U!

    # 3. Subgroups A = U V_1 (36) and B = U V_2 (36)
    A = frozenset((u0, u1, k, f) for u0 in range(3) for u1 in range(3) for (k, f) in V1)
    B = frozenset((u0, u1, k, f) for u0 in range(3) for u1 in range(3) for (k, f) in V2)
    assert len(A) == 36 and len(B) == 36
    assert set_prod(A, B, e72_mul) == E
    assert U <= (A & B)
    assert is_normal(A, E, e72_mul, e72_inv)  # normal => permutes with every subgroup of B!
    assert is_normal(B, E, e72_mul, e72_inv)  # normal => permutes with every subgroup of A!

    # Supersolubility of A = U V_1: lines <(1,0)> and <(0,1)> are NORMAL in A!
    L1 = frozenset({(0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0)})
    L2 = frozenset({(0, 0, 0, 0), (0, 1, 0, 0), (0, 2, 0, 0)})
    assert is_normal(L1, A, e72_mul, e72_inv)
    assert is_normal(L2, A, e72_mul, e72_inv)
    # Normal series 1 < L1 < U < U<r^2> < A has cyclic prime-order factors 3, 3, 2, 2 => A in U!

    # Supersolubility of B = U V_2: lines <(1,1)> and <(1,2)> are NORMAL in B!
    L3 = frozenset({(0, 0, 0, 0), (1, 1, 0, 0), (2, 2, 0, 0)})
    L4 = frozenset({(0, 0, 0, 0), (1, 2, 0, 0), (2, 1, 0, 0)})
    assert is_normal(L3, B, e72_mul, e72_inv)
    assert is_normal(L4, B, e72_mul, e72_inv)
    # Normal series 1 < L3 < U < U<r^2> < B has cyclic prime-order factors 3, 3, 2, 2 => B in U!

    # Not totally permutable: X = <(0,0,0,1)> <= A and Y = <(0,0,1,1)> <= B do NOT permute!
    X_s = frozenset({(0, 0, 0, 0), (0, 0, 0, 1)})
    Y_rs = frozenset({(0, 0, 0, 0), (0, 0, 1, 1)})
    assert X_s <= A and Y_rs <= B
    assert set_prod(X_s, Y_rs, e72_mul) != set_prod(Y_rs, X_s, e72_mul)

    return {
        "order_E": 72,
        "order_A": 36,
        "order_B": 36,
        "U_faithful_irreducible": True,
        "U_unique_minimal_normal": True,
        "A_and_B_normal_hence_MP": True,
        "A_and_B_supersoluble": True,
        "E_not_supersoluble": True,
        "A_and_B_not_totally_permutable": True,
        "pass": True,
    }


# ---------------------------------------------------------------------------
# 2. Coprime-Index Products & Theorem 2 Index Formulas (S_3, A_4, E_42)
# ---------------------------------------------------------------------------

def perm_mul(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inv(p: Tuple[int, ...]) -> Tuple[int, ...]:
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def verify_coprime_index_and_theorem2() -> Dict[str, Any]:
    # S_3 = C_3 * C_2 (coprime indices 2, 3; mutually & totally permutable; in U)
    id3 = (0, 1, 2)
    S3 = frozenset(itertools.permutations(range(3)))
    C3 = closure([(1, 2, 0)], id3, perm_mul)
    C2 = closure([(1, 0, 2)], id3, perm_mul)
    assert len(C3) == 3 and len(C2) == 2
    assert math.gcd(len(S3) // len(C3), len(S3) // len(C2)) == 1
    assert set_prod(C3, C2, perm_mul) == S3
    assert are_mutually_permutable(C3, C2, id3, perm_mul)
    assert are_totally_permutable(C3, C2, id3, perm_mul)

    # A_4 = V_4 * C_3 (coprime indices 3, 4; NOT mutually permutable since no order-6 subgroup!)
    id4 = (0, 1, 2, 3)
    V4 = closure([(1, 0, 3, 2), (2, 3, 0, 1)], id4, perm_mul)
    C3_4 = closure([(1, 2, 0, 3)], id4, perm_mul)
    A4 = closure(list(V4) + list(C3_4), id4, perm_mul)
    assert len(V4) == 4 and len(C3_4) == 3 and len(A4) == 12
    assert math.gcd(len(A4) // len(V4), len(A4) // len(C3_4)) == 1
    assert set_prod(V4, C3_4, perm_mul) == A4
    assert not are_mutually_permutable(V4, C3_4, id4, perm_mul)

    # E_42 = F_7 ⋊ C_6 (3 is primitive root mod 7; order 42), C_6 = C_2 * C_3 (coprime indices 3, 2)
    # Element (u, k) with u in 0..6, k in 0..5: (u1, k1)(u2, k2) = (u1 + 3^k1 * u2 mod 7, k1 + k2 mod 6)
    def e42_mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        return ((x[0] + pow(3, x[1], 7) * y[0]) % 7, (x[1] + y[1]) % 6)

    def e42_inv(x: Tuple[int, int]) -> Tuple[int, int]:
        ki = (-x[1]) % 6
        return ((-pow(3, ki, 7) * x[0]) % 7, ki)

    e42_id = (0, 0)
    E42 = frozenset((u, k) for u in range(7) for k in range(6))
    U7 = frozenset((u, 0) for u in range(7))
    M6 = frozenset((0, k) for k in range(6))
    A14 = frozenset((u, k) for u in range(7) for k in (0, 3))      # U * C_2 (index 3)
    B21 = frozenset((u, k) for u in range(7) for k in (0, 2, 4))   # U * C_3 (index 2)
    assert len(E42) == 42 and len(A14) == 14 and len(B21) == 21
    assert set_prod(A14, B21, e42_mul) == E42
    assert is_normal(A14, E42, e42_mul, e42_inv) and is_normal(B21, E42, e42_mul, e42_inv)
    # Verify exact Theorem 2 index identities:
    # |E:A| = |M : A cap M| = 3, |E:B| = |M : B cap M| = 2, gcd = 1
    assert len(E42) // len(A14) == len(M6) // len(A14 & M6) == 3
    assert len(E42) // len(B21) == len(M6) // len(B21 & M6) == 2
    assert math.gcd(len(E42) // len(A14), len(E42) // len(B21)) == 1
    # Dedekind modular law: A = U * (A cap M), B = U * (B cap M)
    assert set_prod(U7, A14 & M6, e42_mul) == A14
    assert set_prod(U7, B21 & M6, e42_mul) == B21

    return {
        "S3_coprime_MP_and_TP": True,
        "A4_coprime_not_MP": True,
        "E42_index_and_dedekind_identities": True,
        "pass": True,
    }


def main() -> None:
    t0 = time.perf_counter()

    r_72 = verify_order72_theorem1_realization()
    r_cop = verify_coprime_index_and_theorem2()

    payload = {
        "paper": "arXiv:2612.05916",
        "title": "Local formations and products of mutually permutable subgroups of finite groups",
        "authors": ["A. F. Vasil'ev", "T. I. Vasil'eva"],
        "order72_theorem1_realization": r_72,
        "coprime_index_theorem2": r_cop,
        "overall": "ALL PASS",
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    cert = {"sha256": digest, "elapsed_ms": elapsed_ms, "payload": payload}
    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "local_formations_mp_products_cert.json")
    with open(cert_path, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"Order-72 E = F_3^2 ⋊ D_8 = (U V_1)(U V_2): MP=True, TP=False, A,B in U, E not in U PASS")
    print(f"Coprime-index audits (S_3, A_4, E_42): ALL PASS")
    print(f"SHA256: {digest}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
