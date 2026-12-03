"""Exact zero-float verifier for Konstantin Kovalyov (arXiv:2612.01938):
Fragment of the universal theory of the real exponential field T_2.
Verifies exact rational Taylor bounds E_{2n+1}(x), the sharpened T_2 bound
exp(1) <= (48/29)^2 = 2304/841 < 3 < 5 (sharpening Corollary corollary_on_exp(1)
exp(n) < 5^n to exp(n) < 3^n purely inside T_2), and exact generalized Bernoulli
polynomial identities (Proposition proposition_generalized_Bernoulli_small_y).
"""

import ast
import hashlib
from fractions import Fraction
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_calls += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(b in m for b in ("numpy", "scipy", "sympy", "math", "random")):
                    bad_imports += 1
    return floats, bad_calls, bad_imports


def fact(k: int) -> int:
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


def E_poly(deg: int, x: Fraction) -> Fraction:
    s = Fraction(0)
    xp = Fraction(1)
    f = 1
    for k in range(deg + 1):
        if k > 0:
            xp *= x
            f *= k
        s += xp / f
    return s


def binom_frac(y: Fraction, k: int) -> Fraction:
    num = Fraction(1)
    for j in range(k):
        num *= (y - j)
    return num / fact(k)


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    h = hashlib.sha256()

    # 1. Exact T_2 sharpening hierarchy for exp(1) from odd Taylor axioms E_{2n+1}(-1/2) <= exp(-1/2)
    #    => exp(1) = (1/exp(-1/2))^2 <= (1/E_{2n+1}(-1/2))^2
    e1_neg_half = E_poly(1, Fraction(-1, 2))
    assert e1_neg_half == Fraction(1, 2)
    ub_E1 = (1 / e1_neg_half) ** 2
    assert ub_E1 == Fraction(4, 1) < Fraction(5, 1)

    e3_neg_half = E_poly(3, Fraction(-1, 2))
    assert e3_neg_half == Fraction(29, 48)
    ub_E3 = (1 / e3_neg_half) ** 2
    assert ub_E3 == Fraction(2304, 841)
    assert ub_E3 < Fraction(11, 4) < Fraction(3, 1) < Fraction(5, 1)

    # Monotone converging upper-bound tower for odd degrees 1, 3, 5, 7, 9, 11
    prev_ub = Fraction(5, 1)
    ubs: list[Fraction] = []
    for n in range(6):
        deg = 2 * n + 1
        val = E_poly(deg, Fraction(-1, 2))
        assert val > 0
        ub = (1 / val) ** 2
        lb = E_poly(deg, Fraction(1, 2)) ** 2
        assert lb < ub < prev_ub, f"Monotonicity failed at deg={deg}"
        prev_ub = ub
        ubs.append(ub)
        h.update(f"deg={deg}:lb={lb}:ub={ub}\n".encode())

    # 2. Audit Lemma lemma_ineq_for_exp_in_T_2 & negative-half sharpening on 200 rational points in (-1/2, 1/2)
    ineq_checks = 0
    for q in range(-99, 100):
        x = Fraction(q, 200)
        # Tight lower & upper rational enclosures via E_7(x) <= exp(x) <= 1 / E_7(-x)
        lb = E_poly(7, x)
        ub = Fraction(1, 1) / E_poly(7, -x)
        assert lb <= ub
        if x >= 0:
            assert lb >= 1
            assert ub - 1 <= 2 * x
        else:
            assert ub <= 1
            # Negative half is sharpened to 0 <= 1 - exp(x) <= -x (half of Kovalyov's 2|x|!)
            assert 1 - lb <= -x
        ineq_checks += 1

    # 3. Exact Proposition proposition_generalized_Bernoulli_small_y checks:
    #    For odd n and m in {0..n}, sum_{k=0}^n C(m,k) x^k = (1+x)^m identically;
    #    for real y > n and odd n, (1+x)^y >= sum_{k=0}^n C(y,k) x^k checked on integer y > n!
    bern_checks = 0
    for n in (1, 3, 5):
        for m in range(n + 1):
            for num in (-3, -1, 0, 1, 2, 5):
                x = Fraction(num, 4)
                lhs = (1 + x) ** m
                rhs = sum(binom_frac(Fraction(m), k) * (x ** k) for k in range(n + 1))
                assert lhs == rhs
                bern_checks += 1
        for y in range(n + 1, n + 6):
            for num in (-3, -2, -1, 0, 1, 2, 4):
                x = Fraction(num, 4)
                lhs = (1 + x) ** y
                rhs = sum(binom_frac(Fraction(y), k) * (x ** k) for k in range(n + 1))
                assert lhs >= rhs, f"Generalized Bernoulli failed at n={n}, y={y}, x={x}"
                bern_checks += 1

    h.update(f"ineq={ineq_checks}:bern={bern_checks}\n".encode())
    print(f"T2_SHARPENING: E1=>exp(1)<=4<5, E3=>exp(1)<=2304/841<11/4<3<5, tower(6 odd degs) strictly decreasing PASS")
    print(f"T2_INEQ_AND_BERNOULLI: {ineq_checks} local bounds + {bern_checks} generalized Bernoulli checks PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
