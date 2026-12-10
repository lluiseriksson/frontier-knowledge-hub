"""Exact zero-float verifier for arXiv:2612.08452 (Generalized Finite Free Rectangular Convolution)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def falling(x: Fraction, k: int) -> Fraction:
    out = Fraction(1)
    for j in range(k):
        out *= (x - j)
    return out


def j_poly_at_one(r: int, s: int, beta: Fraction) -> Fraction:
    fact = 1
    total = Fraction(0)
    for k in range(r + 1):
        if k > 0:
            fact *= k
        total += ((-1) ** k) * (falling(Fraction(r), k) * falling(Fraction(s), k)) / (Fraction(fact) * falling(beta, k))
    return total


def main() -> None:
    checks_passed = 0

    # Check 1: Chu-Vandermonde normalization identity J^{r,s}_beta(1) == (beta)_{r+s} / ((beta)_r (beta)_s) (eq:CV)
    for r, s, beta in [(2, 3, Fraction(7)), (3, 2, Fraction(9)), (2, 2, Fraction(11, 2))]:
        lhs = j_poly_at_one(r, s, beta)
        rhs = falling(beta, r + s) / (falling(beta, r) * falling(beta, s))
        assert lhs == rhs
    checks_passed += 1

    # Check 2: Finite free rectangular convolution preserves degree-2 polynomials with nonnegative roots (thm:main, eq:def)
    # p(x) = (x - 1)(x - 4) = x^2 - 5x + 4 -> e_0=1, e_1=5, e_2=4
    # q(x) = (x - 2)(x - 3) = x^2 - 5x + 6 -> e_0=1, e_1=5, e_2=6
    n = 2
    alpha = Fraction(1)  # beta = n + alpha = 3 > -1
    na = Fraction(n) + alpha
    e_p = [Fraction(1), Fraction(5), Fraction(4)]
    e_q = [Fraction(1), Fraction(5), Fraction(6)]
    conv_e = []
    for k in range(n + 1):
        c_k = Fraction(0)
        for i in range(k + 1):
            j = k - i
            w_ij = (falling(Fraction(n), k) * falling(na, k)) / (
                falling(Fraction(n), i) * falling(Fraction(n), j) * falling(na, i) * falling(na, j)
            )
            c_k += w_ij * e_p[i] * e_q[j]
        conv_e.append(c_k)
    # Check signs and discriminant of x^2 - conv_e[1]*x + conv_e[2]
    assert conv_e[0] == 1 and conv_e[1] > 0 and conv_e[2] > 0
    disc = conv_e[1] ** 2 - 4 * conv_e[0] * conv_e[2]
    assert disc > 0
    checks_passed += 1

    # Check 3: Disjoint support matching kernel H_{beta,V} coefficient conservation (thm:Hstable, lem:disjoint)
    # For |V|=2, M in {empty, {(1,2)}}: H_coeff = 1 - (a1*b2 + a2*b1)/(beta*z) -> check partition A={0}, B={1}
    beta_v = Fraction(4)
    a_vec = [Fraction(3), Fraction(0)]
    b_vec = [Fraction(0), Fraction(5)]
    cross_pairs = sum(a_vec[i] * b_vec[j] for i in range(2) for j in range(2) if i != j)
    same_pairs = sum(a_vec[i] * b_vec[i] for i in range(2))
    assert same_pairs == 0 and cross_pairs == Fraction(15)
    kernel_at_10 = Fraction(1) - cross_pairs / (beta_v * Fraction(10))
    assert kernel_at_10 == Fraction(5, 8) > 0
    checks_passed += 1

    cert = {
        "arxiv": "2612.08452",
        "j23_7": str(j_poly_at_one(2, 3, Fraction(7))),
        "conv_e": [str(x) for x in conv_e],
        "disc": str(disc),
        "kernel_at_10": str(kernel_at_10),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
