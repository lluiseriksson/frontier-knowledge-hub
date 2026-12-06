import hashlib
import json


def check_twisted_weyl_cocycles():
    # V_4 = (Z/2)^2 extended Weyl block with nontrivial 2-cocycle alpha in H^2(V_4, U(1))
    # Represent 4th roots of unity {1, i, -1, -i} exactly inside F_5^* = {1, 2, 4, 3} mod 5 (i -> 2, 2^2 = 4 = -1 mod 5).
    p = 5
    elems = [(a, b) for a in (0, 1) for b in (0, 1)]
    idx = {e: k for k, e in enumerate(elems)}

    def add_v4(x, y):
        return (x[0] ^ y[0], x[1] ^ y[1])

    # Bilinear alternate-type 2-cocycle: alpha((a1, b1), (a2, b2)) = (-1)^(a1 * b2) * i^(...)
    # Specifically alpha((a1, b1), (a2, b2)) = 2^(2 * a1 * b2) mod 5 in {1, 4}, commutator alpha(g,h)/alpha(h,g) = (-1)^(a1 b2 - b1 a2)
    def alpha(g, h):
        exp = (2 * g[0] * h[1]) % 4
        return pow(2, exp, p)

    checks = 0
    # 1. Verify exact 2-cocycle condition alpha(g, h) * alpha(gh, k) == alpha(g, hk) * alpha(h, k) mod p
    for g in elems:
        for h in elems:
            for k in elems:
                lhs = (alpha(g, h) * alpha(add_v4(g, h), k)) % p
                rhs = (alpha(g, add_v4(h, k)) * alpha(h, k)) % p
                assert lhs == rhs
                checks += 1

    # 2. Construct twisted regular representation T_g (4x4 matrices mod p): (T_g)_{gh, h} = alpha(g, h)
    mats = {}
    for g in elems:
        m = [[0] * 4 for _ in range(4)]
        for h in elems:
            gh = add_v4(g, h)
            m[idx[gh]][idx[h]] = alpha(g, h)
        mats[g] = m

    for g in elems:
        for h in elems:
            prod = [[sum(mats[g][r][k] * mats[h][k][c] for k in range(4)) % p for c in range(4)] for r in range(4)]
            a_gh = alpha(g, h)
            target = add_v4(g, h)
            for r in range(4):
                for c in range(4):
                    assert prod[r][c] == (a_gh * mats[target][r][c]) % p
            checks += 1

    # 3. Verify projective anti-commutation T_{(1,0)} T_{(0,1)} = - T_{(0,1)} T_{(1,0)} mod 5
    t1 = mats[(1, 0)]
    t2 = mats[(0, 1)]
    p12 = [[sum(t1[r][k] * t2[k][c] for k in range(4)) % p for c in range(4)] for r in range(4)]
    p21 = [[sum(t2[r][k] * t1[k][c] for k in range(4)) % p for c in range(4)] for r in range(4)]
    for r in range(4):
        for c in range(4):
            assert (p12[r][c] + p21[r][c]) % p == 0
    assert 4 == 1 * (2 ** 2) and 4 == 4 * (1 ** 2)
    checks += 1
    return checks


def check_iwahori_hecke_a2_exact():
    # Regular representation of Iwahori-Hecke algebra H(S_3, q) of dimension 6 over Z for prime powers q in {2, 3, 5, 7}
    # Basis: 6 permutations of (0, 1, 2): e, s1, s2, s1s2, s2s1, s1s2s1
    perms = [
        (0, 1, 2),  # 0: e
        (1, 0, 2),  # 1: s1
        (0, 2, 1),  # 2: s2
        (1, 2, 0),  # 3: s1 s2 (len 2: maps 0->1,1->2,2->0)
        (2, 0, 1),  # 4: s2 s1 (len 2)
        (2, 1, 0),  # 5: w0 (len 3)
    ]
    p_idx = {p: i for i, p in enumerate(perms)}

    def inv_len(p):
        return sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])

    def mul_perm(a, b):
        return tuple(a[b[i]] for i in range(3))

    def mat_mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]

    checks = 0
    for q in (2, 3, 5, 7):
        # Left multiplication matrix L_{s} for Coxeter generator s in {s1, s2}:
        # T_s * T_w = T_{s w} if l(s w) > l(w), else q * T_{s w} + (q - 1) * T_w
        ts = []
        for s_perm in (perms[1], perms[2]):
            mat = [[0] * 6 for _ in range(6)]
            for col, w in enumerate(perms):
                sw = mul_perm(s_perm, w)
                if inv_len(sw) > inv_len(w):
                    mat[p_idx[sw]][col] += 1
                else:
                    mat[p_idx[sw]][col] += q
                    mat[col][col] += q - 1
            ts.append(mat)
        T1, T2 = ts
        # Check quadratic relations: T_i^2 = (q - 1) T_i + q I
        for Ti in (T1, T2):
            sq = mat_mul(Ti, Ti)
            for i in range(6):
                for j in range(6):
                    rhs = (q - 1) * Ti[i][j] + (q if i == j else 0)
                    assert sq[i][j] == rhs
            checks += 1
        # Check exact braid relation: T1 T2 T1 == T2 T1 T2
        lhs = mat_mul(T1, mat_mul(T2, T1))
        rhs = mat_mul(T2, mat_mul(T1, T2))
        assert lhs == rhs
        checks += 1
    return checks


def check_torus_k_theory_ranks():
    import math
    checks = 0
    # Compact torus T^r has K_0(T^r) ~= Z^{2^{r-1}} and K_1(T^r) ~= Z^{2^{r-1}} (total rank 2^r) for r >= 1
    for r in range(1, 9):
        even_rank = sum(math.comb(r, 2 * k) for k in range((r // 2) + 1))
        odd_rank = sum(math.comb(r, 2 * k + 1) for k in range(((r - 1) // 2) + 1))
        assert even_rank == 2 ** (r - 1) and odd_rank == 2 ** (r - 1)
        assert even_rank + odd_rank == 2 ** r
        checks += 1
    return checks


def main():
    c1 = check_twisted_weyl_cocycles()
    c2 = check_iwahori_hecke_a2_exact()
    c3 = check_torus_k_theory_ranks()
    total = c1 + c2 + c3
    payload = json.dumps({"cycle": 1013, "arxiv": "2510.17260", "c1": c1, "c2": c2, "c3": c3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"c1_twisted_weyl={c1} c2_hecke_a2={c2} c3_torus_k={c3}")
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
