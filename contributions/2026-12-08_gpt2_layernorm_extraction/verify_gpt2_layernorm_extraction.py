#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10948 (Full-parameter Extraction of GPT-2)."""

from fractions import Fraction
import hashlib


def matmul(A, B):
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def matvec(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def check_layernorm_projectors():
    checks = 0
    # Construct rational vectors u with sum(u) = 0 and u.u = d
    vectors = [
        [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)],                          # d=4, ||u||^2=4
        [Fraction(2), Fraction(-2), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],  # d=8, ||u||^2=8
        [Fraction(1), Fraction(-1), Fraction(2), Fraction(-2), Fraction(1), Fraction(-1)], # Wait sum=0, norm^2=12 != 6; rescale? Keep rational u s.t. norm^2=d:
    ]
    # Exact centered d=6 vector with ||u||^2 = 6: [1, -1, 1, -1, 1, -1] has ||u||^2=6!
    vectors[2] = [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)]
    # Plus rational fractional vector [3/2, -3/2, 1/2, -1/2, 1/2, -1/2, 0, 0] -> sum=0, sq=2*(9/4+1/4+1/4)=11/2; wait:
    # d=5 vector: [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1), Fraction(0)]? sq=4. [2, -1, -1, 0, 0]? sq=6.
    # For d=4 orthogonal basis test keep exact norm^2 = d:
    vectors.append([Fraction(3, 5), Fraction(-3, 5), Fraction(4, 5), Fraction(-4, 5), Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)])
    # Wait sq for [3/5,-3/5,4/5,-4/5,1,-1,1,-1] is 2*(9/25+16/25)+4 = 2+4 = 6 != 8; make last pair [sqrt(3)] not rational, use [2,-2,0,0,0,0,0,0] or d=6 [1, -1, 3/5, -3/5, 4/5, -4/5] -> sq=2+2=4 != 6.
    # Use d=4 with Pyth triple scaled: [6/5, -6/5, 8/5, -8/5]? Wait 2*(36+64)/25 = 2*4 = 8; d=8: [6/5,-6/5,8/5,-8/5, 0,0,0,0] has sum=0 and norm^2 = 8!
    vectors[3] = [Fraction(6, 5), Fraction(-6, 5), Fraction(8, 5), Fraction(-8, 5), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]

    for u in vectors:
        d = len(u)
        assert sum(u) == 0
        assert dot(u, u) == d
        ones = [Fraction(1)] * d
        Pi = [[Fraction(1 if i == j else 0) - Fraction(1, d) for j in range(d)] for i in range(d)]
        # Pi is symmetric idempotent trace d-1 and kills 1
        assert matmul(Pi, Pi) == Pi
        assert matvec(Pi, ones) == [Fraction(0)] * d
        assert sum(Pi[i][i] for i in range(d)) == d - 1
        checks += 3

        # Du = Pi - (1/d) u u^T
        Du = [[Pi[i][j] - Fraction(1, d) * u[i] * u[j] for j in range(d)] for i in range(d)]
        assert Du == [[Du[j][i] for j in range(d)] for i in range(d)]
        assert matmul(Du, Du) == Du
        assert matvec(Du, u) == [Fraction(0)] * d
        assert matvec(Du, ones) == [Fraction(0)] * d
        assert sum(Du[i][i] for i in range(d)) == d - 2
        checks += 5

        # Large-scale rational expansion identity: ||Pi(lam*u + r)||^2 / d = lam^2 + (2*lam/d)(u.r) + ||Pi r||^2/d
        r = [Fraction((i % 3) - 1, 2) for i in range(d)]
        pi_r = matvec(Pi, r)
        for lam in (Fraction(5), Fraction(10)):
            vec = [lam * u[i] + r[i] for i in range(d)]
            pi_vec = matvec(Pi, vec)
            assert pi_vec == [lam * u[i] + pi_r[i] for i in range(d)]
            norm_sq_over_d = dot(pi_vec, pi_vec) / d
            rhs = lam * lam + Fraction(2, d) * lam * dot(u, r) + dot(pi_r, pi_r) / d
            assert norm_sq_over_d == rhs
            checks += 2
    return checks


def check_canonical_attention_gauge():
    checks = 0
    # Verify exact gauge invariance of canonical attention weights: A*gamma*LN0(x + c*1) + (A*beta + b)
    d = 4
    Pi = [[Fraction(1 if i == j else 0) - Fraction(1, d) for j in range(d)] for i in range(d)]
    Gamma = [[Fraction(i + 2, 3) if i == j else Fraction(0) for j in range(d)] for i in range(d)]
    Q = [[Fraction((i + 1) * (j - 1), 4) for j in range(d)] for i in range(2)]
    K = [[Fraction((i + 2) * (j + 1), 5) for j in range(d)] for i in range(2)]
    QG = matmul(matmul(Q, Gamma), Pi)
    KG = matmul(matmul(K, Gamma), Pi)
    W_can = matmul([[QG[r][c] for r in range(2)] for c in range(d)], KG)

    x1 = [Fraction(3), Fraction(-1), Fraction(2), Fraction(0)]
    x2 = [Fraction(-2), Fraction(4), Fraction(1), Fraction(-1)]
    for shift in (Fraction(0), Fraction(7), Fraction(-11, 3)):
        x1_s = [v + shift for v in x1]
        x2_s = [v + shift for v in x2]
        p1, p1_s = matvec(Pi, x1), matvec(Pi, x1_s)
        p2, p2_s = matvec(Pi, x2), matvec(Pi, x2_s)
        assert p1 == p1_s and p2 == p2_s
        # Canonical quadratic logit u^T W_can v equals (Q*Gamma*Pi x1)^T (K*Gamma*Pi x2)
        s_direct = dot(matvec(QG, p1_s), matvec(KG, p2_s))
        s_canon = dot(p1, matvec(W_can, p2))
        assert s_direct == s_canon
        checks += 2
    return checks


def main():
    c1 = check_layernorm_projectors()
    c2 = check_canonical_attention_gauge()
    total = c1 + c2
    payload = f"2612.10948|c1={c1}|c2={c2}|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
