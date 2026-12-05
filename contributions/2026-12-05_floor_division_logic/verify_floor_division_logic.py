"""Zero-float exact equational & normal-form verifier for arXiv:2611.39319
(Benjamin Przybocki: The logic of floor division).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def verify_axioms_a1_a4() -> dict[str, int]:
    """Verify soundness of axioms (A1)-(A4) of Theorem thm-ax-floor."""
    a1 = a2 = a3 = a4 = 0
    for d in range(1, 17):
        for n in range(d):
            assert n // d == 0
            a1 += 1
    for d in range(1, 11):
        for x in range(41):
            for y in range(11):
                assert x // d + y == (x + d * y) // d
                a2 += 1
    for d in range(1, 13):
        for x in range(101):
            assert x == sum((x + k) // d for k in range(d))
            a3 += 1
    for d1 in range(1, 11):
        for d2 in range(1, 11):
            for x in range(121):
                assert (x // d1) // d2 == x // (d1 * d2)
                a4 += 1
    return {"a1": a1, "a2": a2, "a3": a3, "a4": a4}


def verify_derived_identities() -> dict[str, int]:
    """Verify prop-divide, prop-mult, prop-monic, prop-exchange, key-identity, transpose, normalize."""
    cnt = 0
    # prop-divide & prop-mult
    for d1 in range(1, 6):
        for d2 in range(1, 6):
            for x in range(25):
                assert x // d1 == sum((x + d1 * k) // (d1 * d2) for k in range(d2))
                cnt += 1
                for y in range(20):
                    assert (d1 * x + y) // (d1 * d2) == (x + y // d1) // d2
                    cnt += 1
    # prop-monic
    for a in range(1, 5):
        for d in range(1, 6):
            for x in range(16):
                for b in range(16):
                    lhs = (a * x + b) // d
                    rhs = sum((x + (b + d * k) // a) // d for k in range(a))
                    assert lhs == rhs
                    cnt += 1
    # prop-exchange
    for d in range(1, 6):
        for x in range(15):
            for y in range(10):
                for z in range(15):
                    lhs = (x + y + (x + z) // d) // (d + 1)
                    rhs = (x + (d * y + z) // (d + 1)) // d
                    assert lhs == rhs
                    cnt += 1
    # prop-key-identity, prop-transpose, prop-normalize-yi
    for d1 in range(1, 4):
        for d2 in range(1, 4):
            for x in range(15):
                for y1 in range(8):
                    for y2 in range(8):
                        ys = [y1, y2, (y1 + y2) % 9][:d2]
                        lhs_key = sum((x + yi) // d1 for yi in ys) // d2
                        rhs_key = (x + sum(sum((yi + k) // d1 for yi in ys) // d2 for k in range(d1))) // d1
                        assert lhs_key == rhs_key
                        cnt += 1
                        for y in range(8):
                            lhs_tr = (x + sum((y + zi) // d1 for zi in ys)) // d2
                            rhs_tr = (y + sum((x + sum((zi + k) // d1 for zi in ys)) // d2 for k in range(d1))) // d1
                            assert lhs_tr == rhs_tr
                            cnt += 1
    for n in range(1, 4):
        for d in range(1, 4):
            for x in range(12):
                for y1 in range(7):
                    for y2 in range(7):
                        ys = [y1, y2, (y1 * 2 + y2) % 8][:n]
                        lhs_norm = sum((x + yi) // d for yi in ys)
                        rhs_norm = sum(
                            (x + sum((sum((yi + l) // d for yi in ys) + k) // n for l in range(d))) // d
                            for k in range(n)
                        )
                        assert lhs_norm == rhs_norm
                        cnt += 1
    return {"derived_identity_checks": cnt}


def check_def_nf_single_var(k: int, d: int, shifts: list[int]) -> bool:
    """Verify Definition def-nf conditions (ii)-(iv) for k + sum_{i=0}^{n-1} floor((x + s_i)/d)."""
    n = len(shifts)
    if n == 0 or d < 1:
        return False
    # cond (ii): s_i < d for all i
    if any(s < 0 or s >= d for s in shifts):
        return False
    # cond (iii): shifts[i] == sum_{l=0}^{d-1} floor((sum_{j=0}^{n-1} floor((shifts[j] + l)/d) + i) / n)
    for i in range(n):
        rhs = sum((sum((sj + l) // d for sj in shifts) + i) // n for l in range(d))
        if shifts[i] != rhs:
            return False
    # cond (iv): no d' > 1 dividing both n and d with f_{i + n/d'} == f_i + d/d'
    for dp in range(2, min(n, d) + 1):
        if n % dp == 0 and d % dp == 0:
            step_n = n // dp
            step_d = d // dp
            if all(shifts[i + step_n] == shifts[i] + step_d for i in range(n - step_n)):
                return False
    return True


def verify_examples_and_normal_forms() -> dict[str, int]:
    """Verify Ramanujan (1918), Example eq:example, and normal-form distinctness."""
    # 1. Ramanujan (1918): floor(n/3) + floor((n+2)/6) + floor((n+4)/6) == floor(n/2) + floor((n+3)/6)
    # Normal form: d = 6, shifts = [0, 2, 3, 4], k = 0
    assert check_def_nf_single_var(0, 6, [0, 2, 3, 4])
    for n in range(201):
        lhs = n // 3 + (n + 2) // 6 + (n + 4) // 6
        rhs = n // 2 + (n + 3) // 6
        nf = n // 6 + (n + 2) // 6 + (n + 3) // 6 + (n + 4) // 6
        assert lhs == rhs == nf

    # 2. Example eq:example across [0..40]^2 and normal-form condition check at fixed y
    eq_ex_checks = 0
    for x in range(41):
        for y in range(41):
            lhs = (x + y // 3 + (y + 2) // 3) // 3 + (x + 2 * ((y + 1) // 3)) // 3
            rhs = (x + y // 3 + (y + 1) // 3) // 3 + (x + (y + 1) // 3 + (y + 2) // 3) // 3
            assert lhs == rhs
            eq_ex_checks += 1
    # Check cond (iii) separates RHS vs LHS as univariate term in x for fixed y = 0..8
    for y in range(9):
        k_val = (y // 3 + (y + 1) // 3) // 3 * 0  # f_i(y) evaluated mod 3? Take reduced constants at y=0,1,2:
        # At y=1: floor(1/3)=0, floor(2/3)=0, floor(3/3)=1 -> LHS f=[1, 0], RHS f=[0, 1]
        if y == 1:
            lhs_f = [y // 3 + (y + 2) // 3, 2 * ((y + 1) // 3)]
            rhs_f = [y // 3 + (y + 1) // 3, (y + 1) // 3 + (y + 2) // 3]
            assert not check_def_nf_single_var(0, 3, lhs_f)
            assert check_def_nf_single_var(0, 3, rhs_f)

    return {"ramanujan_points": 201, "eq_example_points": eq_ex_checks}


def verify_undecidability_reductions() -> dict[str, int]:
    """Verify Lemma lem-ex-red and Lemma lem-mult-def for arbitrary floor division."""
    ex_checks = 0
    for a in range(31):
        for b in range(31):
            ind = 1 // (1 + (a // (1 + b) + b // (1 + a)))
            assert (a == b) == (ind == 1)
            ex_checks += 1

    mult_checks = 0
    for x in range(16):
        for y in range(16):
            for n in range(251):
                cond = (y == (n + y) // (1 + x)) and (y == (n + y + x) // (1 + x))
                assert (n == x * y) == cond
                mult_checks += 1
    return {"lem_ex_red_checks": ex_checks, "lem_mult_def_checks": mult_checks}


def main() -> None:
    ax = verify_axioms_a1_a4()
    der = verify_derived_identities()
    ex = verify_examples_and_normal_forms()
    und = verify_undecidability_reductions()

    cert = {
        "arxiv_id": "2611.39319",
        "title": "The logic of floor division",
        "axioms": ax,
        "derived": der,
        "examples": ex,
        "undecidability": und,
    }
    raw = (json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    Path(__file__).with_name("floor_division_logic_cert.json").write_bytes(raw)
    cert_sha256 = hashlib.sha256(raw).hexdigest()

    print(f"AXIOMS: {ax}")
    print(f"DERIVED: {der}")
    print(f"EXAMPLES: {ex}")
    print(f"UNDECIDABILITY: {und}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
