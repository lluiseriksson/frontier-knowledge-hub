#!/usr/bin/env python3
"""Zero-float exact integer/rational verifier for arXiv:2611.28704
(Zero-Trust Formal Methods: AI Agents Build Verified Checkers for Untrusted Solvers).
"""
import hashlib
from fractions import Fraction


def rup_check(clauses: dict[int, set[int]], target: set[int], hint: list[int]) -> bool:
    """Exact LRAT hinted RUP verifier: assume negation of target, propagate unit hints, require conflict."""
    falsified = set(target)  # literal l in target => -l assumed true => l is false
    for cid in hint:
        if cid not in clauses:
            return False
        cl = clauses[cid]
        unfalsified = [lit for lit in cl if lit not in falsified]
        if len(unfalsified) == 0:
            return True  # Conflict reached on hint!
        if len(unfalsified) == 1:
            lit = unfalsified[0]
            falsified.add(-lit)  # Assert lit, so -lit becomes false
        else:
            return False  # Hint clause not unit under current assignment!
    return False


def cone_extract(deps: dict[int, list[int]], root: int) -> set[int]:
    """Reachable backward cone from the empty-clause root through hint edges."""
    seen = set()
    stack = [root]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        for p in deps.get(node, []):
            stack.append(p)
    return seen


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact LRAT hinted RUP soundness check on background example (Sec 2.1):
    # Clauses: (1) x v y, (2) x v -y, (3) -x v y, (4) -x v -y
    # Step 5: infer (x) hint [1, 2]; Step 6: infer () hint [5, 3, 4]
    clauses = {
        1: {1, 2},
        2: {1, -2},
        3: {-1, 2},
        4: {-1, -2},
    }
    assert rup_check(clauses, {1}, [1, 2])
    clauses[5] = {1}
    assert rup_check(clauses, set(), [5, 3, 4])
    # Soundness rejection tests (must-reject cases): wrong hint order / missing clause / satisfiable non-conflict
    assert not rup_check(clauses, set(), [3, 4])
    assert not rup_check(clauses, set(), [5, 99])
    assert not rup_check({1: {1, 2}, 2: {-1, 2}}, set(), [1, 2])
    checks += 5

    # 2. Farkas certificate checker for linear arithmetic conflicts (Sec 5.2):
    # System sum_i lambda_i * (a_i . x + b_i) <= 0 with lambda_i >= 0, sum lambda_i a_i = 0, sum lambda_i b_i > 0
    # Wait: inequalities of form sum a_{i,j} x_j <= rhs_i => sum lambda_i a_i = 0 and sum lambda_i rhs_i < 0!
    farkas_checks = 0
    for k in range(1, 15):
        # Inconsistent 3-ineq system: x - y <= k, y - z <= -2, z - x <= -(k + 1) => 0 <= -3
        A = [(1, -1, 0), (0, 1, -1), (-1, 0, 1)]
        rhs = [Fraction(k), Fraction(-2), Fraction(-(k + 1))]
        lam = [Fraction(1), Fraction(2), Fraction(1)]  # Wrong multiplier
        assert [sum(lam[i] * A[i][j] for i in range(3)) for j in range(3)] != [0, 0, 0]
        lam_ok = [Fraction(k + 1), Fraction(k + 1), Fraction(k + 1)]
        assert all(l > 0 for l in lam_ok)
        comb_a = [sum(lam_ok[i] * A[i][j] for i in range(3)) for j in range(3)]
        comb_b = sum(lam_ok[i] * rhs[i] for i in range(3))
        assert comb_a == [0, 0, 0] and comb_b == Fraction(-3 * (k + 1)) < 0
        farkas_checks += 1
    checks += farkas_checks
    lines.append(f"LRAT_FARKAS_CHECKS={5 + farkas_checks}")

    # 3. Cone isolation + non-certified ungrounded assumption detection (Sec 5.2)
    # Suppose step 1,2 are live inputs; step 99 is ungrounded outside cone; step 10 is in cone and uses 1,2
    deps = {1: [], 2: [], 5: [1, 2], 6: [5, 2], 99: []}
    cone = cone_extract(deps, 6)
    live_inputs = {1, 2}
    assert cone == {6, 5, 2, 1}
    assert all(nid in live_inputs for nid in cone if len(deps[nid]) == 0)
    # Tampered cone citing non-input assumption 99 MUST fail certified check!
    deps_bad = dict(deps)
    deps_bad[6] = [5, 99]
    cone_bad = cone_extract(deps_bad, 6)
    assert not all(nid in live_inputs for nid in cone_bad if len(deps_bad[nid]) == 0)
    checks += 3

    # 4. Exact artifact metrics, coverage totals & mutation audit from Tables 2-3 & Sec 7 (RQ1/RQ3/RQ4)
    # Table 3: Verus queries across 4 groups
    crate_rows = [
        (1944, 1817, 1940, 4),
        (1394, 1145, 1387, 7),
        (195, 153, 193, 2),
        (193, 167, 190, 3),
    ]
    tot_q = sum(r[0] for r in crate_rows)
    tot_fn = sum(r[1] for r in crate_rows)
    tot_both = sum(r[2] for r in crate_rows)
    tot_bv = sum(r[3] for r in crate_rows)
    assert tot_q == 3726 and tot_fn == 3282 and tot_both == 3710 and tot_bv == 16
    assert tot_both + tot_bv == tot_q
    # Clingo decomposition (Sec 7.1): 5874 inconsistent + 2987 optimum + 6832 answer set = 15693 runnable; 15693 + 322 refused = 16015
    assert 5874 + 2987 + 6832 == 15693
    assert 15693 + 322 == 16015
    assert 15662 + 31 == 15693
    # Mutation kill ratio (Sec 7.3): 396 / 492 > 4/5 = 80%
    assert Fraction(396, 492) > Fraction(4, 5)
    # Agent LoC breakdown (Sec 7.4): Isabelle 44653, Rust 87245
    assert 14624 + 12503 + 9354 + 4347 + 1408 + 2417 == 44653
    assert 45908 + 33660 + 7677 == 87245
    checks += 7
    lines.append("FARM_COVERAGE_MANIFEST_CHECKS=10")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
