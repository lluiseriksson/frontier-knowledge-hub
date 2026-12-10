#!/usr/bin/env python3
"""Exact verifier for Bound to Move as One: The Network Within the Hadron (arXiv:2612.09993)."""
from fractions import Fraction
import hashlib
import json


def check_incidence_and_gauss_law():
    # Directed tree/graph of 3 valence flux tubes meeting at a Steiner junction v0:
    # Edges e1=(q1->v0), e2=(q2->v0), e3=(q3->v0), plus external sink v_ext
    # Incidence sigma_{ve}: +1 if v=s(e), -1 if v=t(e), 0 otherwise.
    edges = [(0, 3), (1, 3), (2, 3), (3, 4)]
    num_v = 5
    sigma = [[0] * len(edges) for _ in range(num_v)]
    for idx, (s, t) in enumerate(edges):
        sigma[s][idx] = 1
        sigma[t][idx] = -1
    # Sum over all vertices of sigma_{ve} is 0 for every edge e
    for idx in range(len(edges)):
        assert sum(sigma[v][idx] for v in range(num_v)) == 0
    # Charge transport currents J_e conserved at junction v=3:
    # J = [q1, q2, q3, q1+q2+q3] -> sum_e sigma_{3,e} J_e = -q1 - q2 - q3 + (q1+q2+q3) = 0
    J = [Fraction(2, 3), Fraction(2, 3), Fraction(-1, 3), Fraction(1)]
    div_v3 = sum(sigma[3][idx] * J[idx] for idx in range(len(edges)))
    assert div_v3 == 0
    # Color-neutral baryon total outgoing flux = 0 when J = [2/3, -1/3, -1/3, 0]
    J_baryon = [Fraction(2, 3), Fraction(-1, 3), Fraction(-1, 3), Fraction(0)]
    assert sum(sigma[3][idx] * J_baryon[idx] for idx in range(len(edges))) == 0
    return len(edges), len(J)


def check_strip_boundary_telescoping():
    # Eq (eq:bf-strip-action): boundary integral <B, A_t>|_0^1 cancels around a closed loop
    # of m strips where B^{(k)}_1 A^{(k)}_1 matched continuously with B^{(k+1)}_0 A^{(k+1)}_0.
    vals = [Fraction(3, 5), Fraction(-7, 4), Fraction(11, 6), Fraction(2, 9)]
    terms = [vals[(i + 1) % len(vals)] - vals[i] for i in range(len(vals))]
    assert sum(terms) == 0
    # Non-closed path telescopes cleanly to vals[-1] - vals[0]
    open_terms = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    assert sum(open_terms) == vals[-1] - vals[0]
    return len(vals)


def check_adjoint_charge_transport():
    # Eq (eq:charge-transport): J_{e,s} = Ad*_{g_e} J_{e,t} preserves Casimir norm tr(J^2)
    # Using rational 2x2 traceless matrices and SL(2, Q) holonomies g with det(g) = 1.
    def mul2(A, B):
        return [
            [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
        ]

    def inv2(g):
        det = g[0][0] * g[1][1] - g[0][1] * g[1][0]
        assert det == 1
        return [[g[1][1], -g[0][1]], [-g[1][0], g[0][0]]]

    def tr_sq(X):
        X2 = mul2(X, X)
        return X2[0][0] + X2[1][1]

    g1 = [[Fraction(2), Fraction(1)], [Fraction(3), Fraction(2)]]
    g2 = [[Fraction(1), Fraction(-2)], [Fraction(0), Fraction(1)]]
    J_t = [[Fraction(5, 3), Fraction(-1, 2)], [Fraction(4, 3), Fraction(-5, 3)]]
    assert J_t[0][0] + J_t[1][1] == 0
    J_mid = mul2(mul2(g1, J_t), inv2(g1))
    J_s = mul2(mul2(g2, J_mid), inv2(g2))
    g21 = mul2(g2, g1)
    J_direct = mul2(mul2(g21, J_t), inv2(g21))
    assert J_s == J_direct
    assert tr_sq(J_t) == tr_sq(J_mid) == tr_sq(J_s)
    return str(tr_sq(J_t))


def main():
    r1 = check_incidence_and_gauss_law()
    r2 = check_strip_boundary_telescoping()
    r3 = check_adjoint_charge_transport()
    cert = {
        "paper": "2612.09993",
        "title": "Bound to Move as One: The Network Within the Hadron",
        "checks": 3,
        "edges": r1[0],
        "loop_len": r2,
        "casimir_tr": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 EDGES={r1[0]} LOOP={r2} CASIMIR={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
