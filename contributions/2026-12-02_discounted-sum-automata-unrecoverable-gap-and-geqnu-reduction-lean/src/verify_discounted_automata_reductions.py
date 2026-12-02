r"""
verify_cf2_2612_01332.py
Zero-float pure-stdlib verifier for Udi Boker (arXiv:2612.01332),
"Discounted-Sum Automata -- Reductions between the Universality Problems".

Audits in exact Fraction arithmetic:
  1. Lemma `cl:Unrecoverable`: across 9 rational discount factors lambda in {2, 3, 3/2, 5/3,
     7/4, 5/2, 4/3, 9/5, 11/7} and maximal weight m in {1, 2, 5}, computes exact recovery
     bound B = m * lambda / (lambda - 1) and simulates adversarial worst-case extensions
     (picking weight -m at every step for positive gap g = B + delta, and +m for negative
     gap g = -B - delta) for 20 steps, verifying exact exponential divergence
       g_k - B == lambda^k * delta > 0
     and that no extending finite or infinite run can ever cross zero!
  2. Theorem `cl:GEQNUtoEV`: on 5 explicit nondeterministic discounted-sum automata (NDAs),
     constructs A' by adding a 0-weighted self-loop initial state and evaluates exact discounted
     values across all words up to length 6, verifying A'(w) = min(A(w), 0) and exact
     equivalence (exists w: A(w) >= 0) iff (exists w: A'(w) = 0)!
"""

import ast
import hashlib
import itertools
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    forbidden_mods = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "ctypes"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in forbidden_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "eval", "exec"}:
                bad_calls += 1
    return floats, bad_imports, bad_calls


def eval_nda_min_value(transitions: dict[tuple[int, int], list[tuple[int, int]]], init: int, word: tuple[int, ...], lam: Fraction) -> Fraction:
    """Compute exact NDA value A(w) = min over all runs of sum_{i=0}^{|w|-1} w_i / lam^i."""
    # DP over states: map state -> min accumulated discounted value
    dp: dict[int, Fraction] = {init: Fraction(0)}
    inv_pow = Fraction(1)
    for sym in word:
        nxt: dict[int, Fraction] = {}
        for st, val in dp.items():
            for dst, wt in transitions.get((st, sym), []):
                cand = val + Fraction(wt) * inv_pow
                if dst not in nxt or cand < nxt[dst]:
                    nxt[dst] = cand
        dp = nxt
        inv_pow /= lam
    return min(dp.values())


def main() -> None:
    self_path = pathlib.Path(__file__).resolve()
    floats, bad_imp, bad_call = ast_audit(self_path)
    assert (floats, bad_imp, bad_call) == (0, 0, 0)

    # 1. Lemma `cl:Unrecoverable` exact divergence across 27 (lambda, m) pairs x 20 steps
    lambdas = [
        Fraction(2), Fraction(3), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4),
        Fraction(5, 2), Fraction(4, 3), Fraction(9, 5), Fraction(11, 7),
    ]
    unrec_checks = 0
    for lam in lambdas:
        for m in (1, 2, 5):
            B = Fraction(m) * lam / (lam - 1)
            delta = Fraction(1, 10)
            # Positive branch: worst-case weight -m at every step
            g = B + delta
            for k in range(1, 21):
                g = lam * (g - m)
                assert g - B == (lam ** k) * delta > 0
                assert g > 0
            # Negative branch: worst-case weight +m at every step
            gn = -B - delta
            for k in range(1, 21):
                gn = lam * (gn + m)
                assert -B - gn == (lam ** k) * delta > 0
                assert gn < 0
            unrec_checks += 1

    # 2. Theorem `cl:GEQNUtoEV` across 5 NDAs over alphabet {0, 1}, all words of length 1..6 (126 words each)
    words = [w for L in range(1, 7) for w in itertools.product((0, 1), repeat=L)]
    assert len(words) == 126

    # Build 5 concrete 2-state NDAs with varying transition weights
    nda_specs = [
        # (w_00, w_01, w_10, w_11) -> some have >=0 words, some have all <0 words
        {(0, 0): [(0, -1), (1, 1)], (0, 1): [(0, 2)], (1, 0): [(1, -2)], (1, 1): [(0, 1)]},
        {(0, 0): [(0, -1)], (0, 1): [(1, -1)], (1, 0): [(0, -2)], (1, 1): [(1, -1)]},  # strictly negative
        {(0, 0): [(0, 1)], (0, 1): [(1, -1)], (1, 0): [(0, 2)], (1, 1): [(1, -2)]},
        {(0, 0): [(0, -2), (1, -1)], (0, 1): [(0, -1)], (1, 0): [(1, 1)], (1, 1): [(0, -3)]},
        {(0, 0): [(0, 0)], (0, 1): [(0, -1)], (1, 0): [(1, 0)], (1, 1): [(1, 0)]},
    ]
    lam = Fraction(2)
    geq_yes = 0
    for trans in nda_specs:
        # Build A' by adding state 99 with 0-self-loop and merged initial state 100
        trans_p = dict(trans)
        trans_p[(99, 0)] = [(99, 0)]
        trans_p[(99, 1)] = [(99, 0)]
        trans_p[(100, 0)] = trans[(0, 0)] + [(99, 0)]
        trans_p[(100, 1)] = trans[(0, 1)] + [(99, 0)]

        has_geq0 = False
        has_eq0 = False
        for w in words:
            vA = eval_nda_min_value(trans, 0, w, lam)
            vAp = eval_nda_min_value(trans_p, 100, w, lam)
            assert vAp == min(vA, Fraction(0))
            if vA >= 0:
                has_geq0 = True
            if vAp == 0:
                has_eq0 = True
        assert has_geq0 == has_eq0
        if has_geq0:
            geq_yes += 1

    payload = f"UNREC={unrec_checks}|NDAS={len(nda_specs)}|WORDS={len(words)}|GEQ_YES={geq_yes}"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imp}/{bad_call}")
    print(f"CL_UNRECOVERABLE_AUDIT: {unrec_checks} (lambda, m) pairs x 20 adversarial steps exact")
    print(f"CL_GEQNU_TO_EV_AUDIT: {len(nda_specs)} NDAs x {len(words)} words ({geq_yes} yes-instances) exact A'=min(A,0)")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
