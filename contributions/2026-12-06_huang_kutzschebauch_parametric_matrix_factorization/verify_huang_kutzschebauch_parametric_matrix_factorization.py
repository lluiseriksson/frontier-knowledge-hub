import hashlib
import json
from fractions import Fraction


def p_trim(p):
    p = list(p)
    while len(p) > 0 and p[-1] == 0:
        p.pop()
    return p


def p_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return p_trim(res)


def p_sub(a, b):
    return p_add(a, [-x for x in b])


def p_mul(a, b):
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    return p_trim(res)


def p_divmod(a, b):
    a = p_trim(a)
    b = p_trim(b)
    assert len(b) > 0
    if len(a) < len(b):
        return [], a
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    r = list(a)
    inv_lc = Fraction(1) / b[-1]
    while len(r) >= len(b) and len(r) > 0:
        shift = len(r) - len(b)
        coeff = r[-1] * inv_lc
        q[shift] = coeff
        for i in range(len(b)):
            r[shift + i] -= coeff * b[i]
        r = p_trim(r)
    return p_trim(q), r


def m_mul(A, B):
    return [
        [p_add(p_mul(A[0][0], B[0][0]), p_mul(A[0][1], B[1][0])),
         p_add(p_mul(A[0][0], B[0][1]), p_mul(A[0][1], B[1][1]))],
        [p_add(p_mul(A[1][0], B[0][0]), p_mul(A[1][1], B[1][0])),
         p_add(p_mul(A[1][0], B[0][1]), p_mul(A[1][1], B[1][1]))],
    ]


def elem_upper(q):
    return [[[Fraction(1)], q], [[], [Fraction(1)]]]


def elem_lower(q):
    return [[[Fraction(1)], []], [q, [Fraction(1)]]]


def sl2_poly_factorize(M):
    """Exact Euclidean SL_2(Q[z]) factorization into alternating unitriangular factors (Section 2.1)."""
    # Given M with det(M) = 1: apply row elementary operations reducing first column to (alpha, 0)^T!
    factors = []  # store inverse operations so product(factors) == M!
    cur = [[p_trim(M[0][0]), p_trim(M[0][1])], [p_trim(M[1][0]), p_trim(M[1][1])]]
    while cur[1][0]:
        if len(cur[0][0]) >= len(cur[1][0]):
            q, _r = p_divmod(cur[0][0], cur[1][0])
            if q:
                cur = m_mul(elem_upper([-c for c in q]), cur)
                factors.append(elem_upper(q))
        if not cur[0][0]:
            cur = m_mul(elem_upper([Fraction(1)]), cur)
            factors.append(elem_upper([Fraction(-1)]))
        if cur[1][0]:
            q2, _r2 = p_divmod(cur[1][0], cur[0][0])
            if q2:
                cur = m_mul(elem_lower([-c for c in q2]), cur)
                factors.append(elem_lower(q2))
    # Now cur[1][0] == 0 and det = cur[0][0]*cur[1][1] = [1] -> alpha = cur[0][0][0] in Q^*
    assert not cur[1][0] and len(cur[0][0]) == 1 and len(cur[1][1]) == 1
    alpha = cur[0][0][0]
    assert cur[1][1][0] == Fraction(1) / alpha
    diag_factors = [
        elem_upper([alpha]),
        elem_lower([-Fraction(1) / alpha]),
        elem_upper([alpha]),
        elem_upper([Fraction(-1)]),
        elem_lower([Fraction(1)]),
        elem_upper([Fraction(-1)]),
    ]
    # Note remaining matrix cur = diag(alpha, 1/alpha) * U(cur[0][1] / alpha)
    u_rem = elem_upper(p_mul([Fraction(1) / alpha], cur[0][1]))
    all_factors = factors + diag_factors + [u_rem]
    prod = [[[Fraction(1)], []], [[], [Fraction(1)]]]
    for F in all_factors:
        prod = m_mul(prod, F)
    return all_factors, prod


def verify_parametric_factorization():
    checks = 0
    # 1. Exact Q[z] matrices in SL_2(Q[z]) formed as non-trivial products of upper/lower polynomial shears
    polys = [
        ([Fraction(1), Fraction(2)], [Fraction(-1), Fraction(0), Fraction(1)], [Fraction(3), Fraction(-1)]),
        ([Fraction(0), Fraction(1), Fraction(1)], [Fraction(2), Fraction(-3)], [Fraction(1), Fraction(1), Fraction(2)]),
        ([Fraction(2), Fraction(0), Fraction(1)], [Fraction(1), Fraction(4)], [Fraction(-2), Fraction(1), Fraction(1)]),
    ]
    for p1, p2, p3 in polys:
        M = m_mul(m_mul(elem_upper(p1), elem_lower(p2)), elem_upper(p3))
        M = m_mul(M, elem_lower([Fraction(1), Fraction(-1)]))
        detM = p_sub(p_mul(M[0][0], M[1][1]), p_mul(M[0][1], M[1][0]))
        assert detM == [Fraction(1)]
        factors, recon = sl2_poly_factorize(M)
        assert recon == M
        assert all(p_sub(p_mul(F[0][0], F[1][1]), p_mul(F[0][1], F[1][0])) == [Fraction(1)] for F in factors)
        checks += 3

    # 2. Field case (deg=0 over Q): verify exact 4-factor LULU (lower * upper * lower * upper) construction!
    # Any M in SL_2(Q): [[0, b], [-1/b, d]] or [[a!=0, b], [c, d]]. Over field k, LULU suffices for EVERY M in SL_2(k)!
    sl2_q = [
        ([[], [Fraction(3)]], [[Fraction(-1, 3)], [Fraction(5)]]),  # upper-left 0 forces 1st L shear!
        ([[Fraction(2)], [Fraction(5)]], [[Fraction(1)], [Fraction(3)]]),
        ([[Fraction(7)], [Fraction(3)]], [[Fraction(2)], [Fraction(1)]]),
    ]
    for r0, r1 in sl2_q:
        M = [r0, r1]
        assert p_sub(p_mul(M[0][0], M[1][1]), p_mul(M[0][1], M[1][0])) == [Fraction(1)]
        factors, recon = sl2_poly_factorize(M)
        assert recon == M
        # Explicitly verify exact <=4-factor unitriangular factorization over Q directly!
        a0 = M[0][0][0] if M[0][0] else Fraction(0)
        b0 = M[0][1][0] if M[0][1] else Fraction(0)
        c0 = M[1][0][0] if M[1][0] else Fraction(0)
        d0 = M[1][1][0] if M[1][1] else Fraction(0)
        if b0 != 0:
            explicit = m_mul(
                m_mul(elem_lower([(d0 - 1) / b0]), elem_upper([b0])),
                elem_lower([(a0 - 1) / b0]),
            )
        else:
            explicit = m_mul(
                m_mul(elem_lower([(c0 + d0 - 1) / a0]), elem_upper([a0])),
                m_mul(elem_lower([(a0 - 1) / a0]), elem_upper([Fraction(-1)])),
            )
        assert explicit == M
        checks += 2
    return checks


def main():
    total = verify_parametric_factorization()
    payload = {"cycle": 981, "arxiv": "2512.01071", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
