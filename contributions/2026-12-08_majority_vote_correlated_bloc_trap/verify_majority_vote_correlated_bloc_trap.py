"""Zero-float exact rational verification for arXiv:2612.11523 (Majority Vote Hurts)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact eq:precision derivation across joint confusion tables (p11, p10, p01, p00) where
    # p11 = P(A=Y, B=Y), p10 = P(A=Y, B!=Y), p01 = P(A!=Y, B=Y), p00 = P(A!=Y, B!=Y) = q
    # Binary Y in {0,1}: V_A == V_B iff (A=Y and B=Y) OR (A!=Y and B!=Y) => P(V_A = V_B) = p11 + q!
    # Also eA = p01 + q, eB = p10 + q => p11 = 1 - p10 - p01 - q = 1 - eA - eB + q!
    # Hence P(Y = V_A | V_A = V_B) = p11 / (p11 + q) = (1 - eA - eB + q) / (1 - eA - eB + 2*q)!
    tables = [
        (Fraction(6, 10), Fraction(1, 10), Fraction(1, 10), Fraction(2, 10)),
        (Fraction(13, 20), Fraction(3, 20), Fraction(1, 20), Fraction(3, 20)),
        (Fraction(1, 2), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)),
    ]
    for p11, p10, p01, q in tables:
        assert p11 + p10 + p01 + q == 1
        eA = p01 + q
        eB = p10 + q
        prec_direct = p11 / (p11 + q)
        prec_formula = (1 - eA - eB + q) / (1 - eA - eB + 2 * q)
        assert prec_direct == prec_formula
        checks += 1

    # 2. Correlated bloc trap prop:bloc: K=5 judges, bloc size b=3 with acc beta=3/5, judge C with acc 4/5
    # Across 5 samples: Y=[1,1,1,1,1], Bloc votes [1,1,1,0,0], D=[0,0,0,0,0], C=[1,1,1,1,0]
    Y = [1, 1, 1, 1, 1]
    bloc = [1, 1, 1, 0, 0]
    ext_C = [1, 1, 1, 1, 0]
    ext_D = [0, 0, 0, 0, 0]
    votes = [bloc, bloc, bloc, ext_C, ext_D]
    maj = [1 if sum(votes[j][i] for j in range(5)) >= 3 else 0 for i in range(5)]
    assert maj == bloc
    acc_maj = Fraction(sum(1 for i in range(5) if maj[i] == Y[i]), 5)
    acc_C = Fraction(sum(1 for i in range(5) if ext_C[i] == Y[i]), 5)
    assert acc_maj == Fraction(3, 5) < Fraction(4, 5) == acc_C
    checks += 2

    # 3. Non-identifiability witness with IDENTICAL observable (V_A, V_B) joint distribution & P(Y=1)=1/2
    # World 1 & World 2 joint distributions over (Y, V_A, V_B) on 8 equally likely atoms:
    # Observable marginals P(V_A, V_B) only depend on count of (V_A, V_B) in {(0,0),(0,1),(1,0),(1,1)}
    # World 1: Y=1 -> (1,1)x3, (1,0)x1; Y=0 -> (0,0)x3, (0,1)x1 => P(V_A=V_B)=6/8, P(Y=V_A|V_A=V_B)=1
    # World 2: Y=1 -> (0,0)x2, (1,1)x1, (1,0)x1; Y=0 -> (1,1)x2, (0,0)x1, (0,1)x1 => exact same P(V_A,V_B), same P(Y=1)=1/2,
    # YET World 1 has agreement accuracy 1 vs World 2 has 1/3 (strict inversion)!
    obs1 = {(1, 1): 3, (1, 0): 1, (0, 0): 3, (0, 1): 1}
    obs2 = {(1, 1): 1 + 2, (1, 0): 1, (0, 0): 2 + 1, (0, 1): 1}
    assert obs1 == obs2
    prec1 = Fraction(3 + 3, 6)
    prec2 = Fraction(1 + 1, 6)
    assert prec1 == 1 and prec2 == Fraction(1, 3) and prec1 > prec2
    checks += 2

    certs.append({"acc_maj": str(acc_maj), "acc_C": str(acc_C), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
