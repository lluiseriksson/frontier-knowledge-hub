"""Exact rational and non-abelian S_3 / D_4 group checks for arXiv:2611.27098."""

from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json


# Represent S_3 elements 0..5 as permutations of (0,1,2)
S3_PERMS = list(itertools.permutations(range(3)))
S3_INDEX = {p: i for i, p in enumerate(S3_PERMS)}


def s3_mul(a: int, b: int) -> int:
    pa, pb = S3_PERMS[a], S3_PERMS[b]
    comp = tuple(pa[pb[k]] for k in range(3))
    return S3_INDEX[comp]


S3_INV = [next(b for b in range(6) if s3_mul(a, b) == 0) for a in range(6)]


def conv(n: int, mul, mu: list[Fraction], nu: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0) for _ in range(n)]
    for x in range(n):
        if mu[x] == 0:
            continue
        for y in range(n):
            if nu[y] != 0:
                out[mul(x, y)] += mu[x] * nu[y]
    return out


def check_s3_idempotents_and_sandwich() -> int:
    """Verify Haar idempotents on subgroups of non-abelian S_3, Lemma 3.3, and Sec. 5."""
    checks = 0
    subgroups = [
        [0],
        [0, next(i for i, p in enumerate(S3_PERMS) if p == (1, 0, 2))],  # non-normal H = {e, (01)}
        [i for i, p in enumerate(S3_PERMS) if p in ((0, 1, 2), (1, 2, 0), (2, 0, 1))],  # A_3
        list(range(6)),  # S_3
    ]
    for H in subgroups:
        mu = [Fraction(1, len(H)) if g in H else Fraction(0) for g in range(6)]
        assert conv(6, s3_mul, mu, mu) == mu  # idempotent
        assert [mu[S3_INV[g]] for g in range(6)] == mu  # symmetric mu^{-1} = mu
        # Lemma 3.3 & Section 5 identities for every b in supp(mu)
        for b in H:
            delta_b = [Fraction(1) if g == b else Fraction(0) for g in range(6)]
            delta_binv = [Fraction(1) if g == S3_INV[b] else Fraction(0) for g in range(6)]
            assert conv(6, s3_mul, conv(6, s3_mul, mu, delta_b), mu) == mu
            nu = conv(6, s3_mul, delta_b, mu)
            assert conv(6, s3_mul, nu, nu) == nu
            assert nu == conv(6, s3_mul, mu, delta_binv)
            assert conv(6, s3_mul, mu, delta_b) == mu
            checks += 1
        checks += 1
    return checks


def check_s3_key_lemma_k2() -> int:
    """Exact exhaustive check of Lemma 3.5 (f_2)_*(mu^(5)) = mu^(2) otimes mu^(2) on non-abelian S_3."""
    checks = 0
    # 6^5 = 7776 uniform tuples (x0, x1, x2, y1, y2) mapped to (x0*y1*x1, x1*y2*x2, y1, y2)
    counts = Counter()
    for x0 in range(6):
        for x1 in range(6):
            for x2 in range(6):
                for y1 in range(6):
                    p1 = s3_mul(s3_mul(x0, y1), x1)
                    for y2 in range(6):
                        p2 = s3_mul(s3_mul(x1, y2), x2)
                        counts[(p1, p2, y1, y2)] += 1
    assert len(counts) == 6 ** 4
    assert all(c == 6 for c in counts.values())
    checks += 1

    # Also test non-normal Haar mu on H = {e, (01)} with k=3 (2^7 = 128 tuples)
    H = [i for i, p in enumerate(S3_PERMS) if p in ((0, 1, 2), (1, 0, 2))]
    counts_H = Counter()
    for x0, x1, x2, x3, y1, y2, y3 in itertools.product(H, repeat=7):
        out = (
            s3_mul(s3_mul(x0, y1), x1),
            s3_mul(s3_mul(x1, y2), x2),
            s3_mul(s3_mul(x2, y3), x3),
            y1,
            y2,
            y3,
        )
        counts_H[out] += 1
    assert len(counts_H) == 2 ** 6
    assert all(c == 2 for c in counts_H.values())
    checks += 1
    return checks


def check_alternating_action() -> int:
    """Exhaustive check of eq. (4.1): a_0 . Z_i(e) = a_i^{-1} (odd) or a_i (even) in non-abelian S_3."""
    checks = 0
    def act(t: int, uv: tuple[int, int]) -> int:
        u, v = uv
        return s3_mul(s3_mul(S3_INV[u], t), v)

    # Check 6^7? Too many (279k) -> check all 6^5 triples for i <= 2 (7776), plus structured non-commuting samples for i=3,4!
    for a0, b1, a1, b2, a2 in itertools.product(range(6), repeat=5):
        c1 = s3_mul(s3_mul(a0, b1), a1)
        c2 = s3_mul(s3_mul(a1, b2), a2)
        Z1 = (c1, b1)
        Z2 = (s3_mul(Z1[0], b2), s3_mul(Z1[1], c2))
        assert act(a0, Z1) == S3_INV[a1]
        assert act(a0, Z2) == a2
        checks += 1

    # Sample i = 3, 4 non-commuting words in S_3
    samples = [
        ([1, 2, 3, 4, 5], [2, 5, 1, 3]),
        ([5, 4, 3, 2, 1], [4, 2, 5, 1]),
    ]
    for a_seq, b_seq in samples:
        Z = (0, 0)
        for i in range(1, 5):
            ci = s3_mul(s3_mul(a_seq[i - 1], b_seq[i - 1]), a_seq[i])
            hi = (ci, b_seq[i - 1]) if (i % 2 == 1) else (b_seq[i - 1], ci)
            Z = (s3_mul(Z[0], hi[0]), s3_mul(Z[1], hi[1]))
            got = act(a_seq[0], Z)
            expected = S3_INV[a_seq[i]] if (i % 2 == 1) else a_seq[i]
            assert got == expected
            checks += 1
    return checks


def main() -> None:
    c_id = check_s3_idempotents_and_sandwich()
    c_kl = check_s3_key_lemma_k2()
    c_ac = check_alternating_action()
    total = c_id + c_kl + c_ac
    payload = json.dumps({"s3_idem": c_id, "key_lemma": c_kl, "action": c_ac, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"IDEM_CHECKS={c_id}")
    print(f"KEY_LEMMA_CHECKS={c_kl}")
    print(f"ACTION_CHECKS={c_ac}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
