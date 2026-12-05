r"""Zero-float exact verification suite for Cycle #519 (arXiv:2611.35932):
Algorithmic properties of the MaxSAT problem in MV-algebras (Hanikova, Manya, Vidal).

Pure Python stdlib, strictly rational fractions.Fraction arithmetic (zero floats, zero randomness).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from typing import Dict, List, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Exact MV-Algebra Semantics over Rational Unit Interval [0, 1]
# ---------------------------------------------------------------------------

def mv_neg(x: F) -> F:
    return 1 - x


def mv_oplus(x: F, y: F) -> F:
    s = x + y
    return F(1) if s >= 1 else s


def mv_otimes(x: F, y: F) -> F:
    s = x + y - 1
    return F(0) if s <= 0 else s


def mv_imp(x: F, y: F) -> F:
    return mv_oplus(mv_neg(x), y)


def mv_vee(x: F, y: F) -> F:
    return x if x >= y else y


def mv_wedge(x: F, y: F) -> F:
    return x if x <= y else y


def mv_equiv(x: F, y: F) -> F:
    return mv_otimes(mv_imp(x, y), mv_imp(y, x))


def mv_k_oplus(k: int, x: F) -> F:
    if k <= 0:
        return F(0)
    s = k * x
    return F(1) if s >= 1 else s


def mv_k_otimes(k: int, x: F) -> F:
    if k <= 0:
        return F(1)
    s = 1 - k * (1 - x)
    return F(0) if s <= 0 else s


# ---------------------------------------------------------------------------
# 2. Section 3: Convex (odot, vee) Fragment vs Concave 2x /\ 2(neg x)
# ---------------------------------------------------------------------------

def verify_sec3_fragments() -> int:
    checks = 0

    # Test concrete 2-MaxSAT instance: clauses x0 \/ x1, neg x0 \/ neg x1, x0 \/ neg x1, neg x0 \/ x1, x0
    # Unsatisfiable jointly (max 4 of 5 satisfiable over Boolean, check also MV_4^2!)
    def eval_clauses(x0: F, x1: F) -> int:
        c = [
            mv_vee(x0, x1),
            mv_vee(mv_neg(x0), mv_neg(x1)),
            mv_vee(x0, mv_neg(x1)),
            mv_vee(mv_neg(x0), x1),
            x0,
        ]
        return sum(1 for v in c if v == 1)

    bool_max = max(eval_clauses(F(a), F(b)) for a in (0, 1) for b in (0, 1))
    grid4 = [F(i, 4) for i in range(5)]
    mv_max = max(eval_clauses(a, b) for a in grid4 for b in grid4)
    assert bool_max == mv_max == 4  # Thm 3.4: Boolean-MaxSAT-OPT == MaxSAT-OPT on clauses
    checks += 1

    # Convexity check on (x0 odot x1) vee (neg x0 odot neg x1) and midpoint inequality across MV_4^2
    def conv_fn(a: F, b: F) -> F:
        return mv_vee(mv_otimes(a, b), mv_otimes(mv_neg(a), mv_neg(b)))

    for x0, x1 in product(grid4, grid4):
        for y0, y1 in product(grid4, grid4):
            mx, my = (x0 + y0) / 2, (x1 + y1) / 2
            assert conv_fn(mx, my) <= (conv_fn(x0, x1) + conv_fn(y0, y1)) / 2
            checks += 1

    # Contrasting concave simple clausal form: 2x /\ 2(neg x) (line 486)
    def simple_concave(x: F) -> F:
        return mv_wedge(mv_k_oplus(2, x), mv_k_oplus(2, mv_neg(x)))

    assert simple_concave(F(0)) == 0
    assert simple_concave(F(1)) == 0
    assert simple_concave(F(1, 2)) == 1
    checks += 3

    return checks


# ---------------------------------------------------------------------------
# 3. Section 4: rho_{1/k} Implicit Definition & MaxSAT-DEC -> SAT Reduction
# ---------------------------------------------------------------------------

def verify_sec4_canonical_reduction() -> int:
    checks = 0

    # Test rho_{1/k} = (y <-> neg((k-1)y)) == 1 iff y == 1/k over fine rational grid
    for k in range(2, 7):
        grid = {F(p, k * d) for d in (1, 2, 3) for p in range(k * d + 1)}
        for y in grid:
            rho = mv_equiv(y, mv_neg(mv_k_oplus(k - 1, y)))
            assert (rho == 1) == (y == F(1, k))
            checks += 1

    # Full Theorem 4.1 reduction test on 3-formula fractional MV instance:
    # phi_1 = x /\ 2*neg x  (max val 2/3 at x=2/3, never 1? wait min(x, min(1, 2-2x)) = 2/3! NOT satisfiable to 1!)
    # Wait: test solvable 2-of-3 instance where fractional unsatisfiable phi takes intermediate value 2/3!
    # phi_1 = x, phi_2 = neg x (if x=1, phi_1=1, phi_2=0; if x=1/2, phi_1=1/2, phi_2=1/2)
    # phi_3 = 2*x \/ neg x (sat for x >= 1/2 or x=0!)
    # Under k=2, does exists x, y, y1, y2, y3 satisfying {rho_{1/2}} U Phi_2 U {y1+y2+y3}?
    grid6 = [F(i, 6) for i in range(7)]

    def eval_inst(x: F) -> List[F]:
        return [x, mv_neg(x), mv_vee(mv_k_oplus(2, x), mv_neg(x))]

    for k in (1, 2, 3):
        # True MaxSAT-DEC(inst, k):
        direct_sat = any(sum(1 for v in eval_inst(x) if v == 1) >= k for x in grid6)
        if k == 1:
            # Disjunction phi_1 \/ phi_2 \/ phi_3
            red_sat = any(mv_vee(mv_vee(eval_inst(x)[0], eval_inst(x)[1]), eval_inst(x)[2]) == 1 for x in grid6)
            assert direct_sat == red_sat == True
            checks += 1
        else:
            # Explicit witnesses in MV_6 for y in {0, 1/k} when k in {2, 3}
            y_opts = [F(0), F(1, k)]
            red_sat = False
            for x in grid6:
                phis = eval_inst(x)
                y = F(1, k)
                rho = mv_equiv(y, mv_neg(mv_k_oplus(k - 1, y)))
                if rho != 1:
                    continue
                for ys in product(y_opts, repeat=3):
                    phi_ok = all(
                        mv_vee(mv_equiv(phis[i], mv_k_oplus(k, ys[i])), mv_neg(ys[i])) == 1
                        and mv_vee(mv_equiv(ys[i], y), mv_neg(ys[i])) == 1
                        for i in range(3)
                    )
                    sum_y = mv_oplus(mv_oplus(ys[0], ys[1]), ys[2])
                    if phi_ok and sum_y == 1:
                        red_sat = True
                        break
                if red_sat:
                    break
            assert direct_sat == red_sat
            assert (k == 2 and red_sat) or (k == 3 and not red_sat)
            checks += 2

    return checks


# ---------------------------------------------------------------------------
# 4. Section 5: Finite MV_N HC Encoding + Sinz Cardinality Counter
# ---------------------------------------------------------------------------

def verify_sec5_finite_mv() -> int:
    checks = 0

    # Test HC on L(S) = {p, q, neg q, p oplus neg q} for N = 2 (MV_2 = {0, 1/2, 1})
    N = 2
    subs = ("p", "q", "nq", "res")
    # Enumerate ALL 2^(4*(N+1)) = 2^12 = 4096 Boolean assignments!
    valid_bools = 0
    for bits in range(1 << 12):
        def e(sub_idx: int, j: int) -> int:
            return (bits >> (sub_idx * 3 + j)) & 1

        hc_ok = True
        # (1a) & (1b): exactly one j in {0..N} true for each subformula (catching j=0!)
        for s_idx in range(4):
            ones = [j for j in range(N + 1) if e(s_idx, j) == 1]
            if len(ones) != 1:
                hc_ok = False
                break
        if not hc_ok:
            continue
        # (2): nq = neg q
        for j in range(N + 1):
            if e(1, j) == 1 and e(2, N - j) != 1:
                hc_ok = False
                break
        if not hc_ok:
            continue
        # (3): res = p oplus nq
        for j in range(N + 1):
            for i in range(N + 1):
                if e(0, j) == 1 and e(2, i) == 1:
                    a = min(N, i + j)
                    if e(3, a) != 1:
                        hc_ok = False
                        break
            if not hc_ok:
                break

        if hc_ok:
            valid_bools += 1
            ip = [j for j in range(N + 1) if e(0, j) == 1][0]
            iq = [j for j in range(N + 1) if e(1, j) == 1][0]
            inq = [j for j in range(N + 1) if e(2, j) == 1][0]
            ires = [j for j in range(N + 1) if e(3, j) == 1][0]
            # Confirm Lemma 5.2 (including i = 0!)
            assert mv_neg(F(iq, N)) == F(inq, N)
            assert mv_oplus(F(ip, N), F(inq, N)) == F(ires, N)
            checks += 2
        else:
            checks += 1
    assert valid_bools == (N + 1) ** 2  # Exactly 9 valid MV_2 valuations over (p, q)!
    checks += 1

    # Verify Sinz sequential counter equivalence for at-least-k out of m=4 Boolean vars:
    # <= (m - k)(not y_1, ..., not y_m) <=> >= k(y_1, ..., y_m)
    m = 4
    for k in range(1, m + 1):
        cap = m - k
        for mask in range(1 << m):
            ys = [(mask >> i) & 1 for i in range(m)]
            neg_ys = [1 - b for b in ys]
            at_least_k = sum(ys) >= k
            if cap == 0:
                seq_ok = all(b == 0 for b in neg_ys)
            else:
                # Existence of sequential counter bits s[i][j] (0<=i<m-1, 0<=j<cap)
                # Standard Sinz encoding:
                # x0 -> s[0][0]; ~xi \/ s[i][0]; ~s[i-1][j] \/ s[i][j]; (~xi \/ ~s[i-1][j-1] \/ s[i][j]); ~xi \/ ~s[i-1][cap-1]
                # Since cap <= 3 and m=4, construct greedy minimal prefix sum directly and verify CNF!
                s = [[1 if sum(neg_ys[: i + 1]) >= j + 1 else 0 for j in range(cap)] for i in range(m - 1)]
                cnf = True
                if neg_ys[0] and not s[0][0]:
                    cnf = False
                for i in range(1, m - 1):
                    if neg_ys[i] and not s[i][0]:
                        cnf = False
                    for j in range(cap):
                        if s[i - 1][j] and not s[i][j]:
                            cnf = False
                    for j in range(1, cap):
                        if neg_ys[i] and s[i - 1][j - 1] and not s[i][j]:
                            cnf = False
                for i in range(1, m):
                    if neg_ys[i] and s[i - 1][cap - 1]:
                        cnf = False
                seq_ok = cnf
            assert seq_ok == at_least_k
            checks += 1

    return checks


# ---------------------------------------------------------------------------
# 5. Section 6: Tableau Branch Invariant, Linearization & Examples 1-2
# ---------------------------------------------------------------------------

def verify_sec6_tableaux() -> int:
    checks = 0

    # Exhaustively test Lemma 6.2 & Lemma 6.5 (MIP linearization) over ALL 7^3 = 343 triples of MV_6
    grid6 = [F(i, 6) for i in range(7)]
    for a1, a2, a3 in product(grid6, grid6, grid6):
        lhs = (mv_oplus(a1, a2) == a3)
        branch = (a1 + a2 <= 1 and a1 + a2 == a3) or (a1 + a2 >= 1 and a3 == 1)
        lin = any(
            a1 + a2 <= 1 + y
            and y <= a1 + a2
            and a3 <= a1 + a2
            and a1 + a2 <= a3 + y
            and y <= a3
            for y in (0, 1)
        )
        assert lhs == branch == lin
        checks += 2

    # Example 1 (lines 988-1000): phi = ((x oplus neg y) oplus neg(x oplus y)) oplus neg(x oplus y)
    # Test satisfiability on MV_4: e.g. x=1, y=0 gives x+y=1 -> neg(x+y)=0 -> x oplus neg y = 1 -> whole phi = 1!
    def ex1(x: F, y: F) -> F:
        z3 = mv_neg(y)
        z4 = mv_oplus(x, y)
        z5 = mv_oplus(x, z3)
        z6 = mv_neg(z4)
        z7 = mv_oplus(z5, z6)
        z8 = mv_oplus(z7, z6)
        return z8

    assert ex1(F(1), F(0)) == 1
    assert any(ex1(x, y) == 1 for x in grid6 for y in grid6)
    checks += 2

    # Example 2 (lines 1249-1269): S = <(x oplus neg y) oplus neg x, neg x, x oplus neg y, x>
    # Maximize satisfied formulas over x, y in MV_6:
    def ex2(x: F, y: F) -> int:
        z3 = mv_neg(x)
        z4 = mv_neg(y)
        z5 = mv_oplus(x, z4)
        z6 = mv_oplus(z5, z3)
        return sum(1 for val in (z6, z3, z5, x) if val == 1)

    opt_ex2 = max(ex2(x, y) for x in grid6 for y in grid6)
    # Wait: x + (1-x) = 1 whenever x=0 gives z3=1, z5=(1-y), z6=(1-y)+1=1 => 3 formulas satisfied (z6, z3, z5? or for y=0: ALL 4? Wait x=0 gives x!=1, z6=1, z3=1, z5=1 -> 3! What about x=1/2, y=0? z3=1/2, z4=1, z5=1, z6=1 -> z6, z5 = 2! What about x=1? z3=0, z6=z5=1 if y=0 -> z6,z5,x = 3!). Can all 4 = 1? No, because x=1 and neg x=1 cannot both hold! So exact MaxSAT-OPT = 3!
    assert opt_ex2 == 3
    assert ex2(F(0), F(0)) == 3 and ex2(F(1), F(0)) == 3
    checks += 2

    return checks


def main() -> None:
    c3 = verify_sec3_fragments()
    c4 = verify_sec4_canonical_reduction()
    c5 = verify_sec5_finite_mv()
    c6 = verify_sec6_tableaux()

    total_checks = c3 + c4 + c5 + c6
    summary = {
        "arxiv_id": "2611.35932",
        "slug": "mv_maxsat_complexity",
        "sec3_checks": c3,
        "sec4_checks": c4,
        "sec5_checks": c5,
        "sec6_checks": c6,
        "total_checks": total_checks,
        "all_pass": True,
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    summary["cert_sha256"] = cert_sha256

    out_path = Path(__file__).with_name("mv_maxsat_complexity_cert.json")
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
