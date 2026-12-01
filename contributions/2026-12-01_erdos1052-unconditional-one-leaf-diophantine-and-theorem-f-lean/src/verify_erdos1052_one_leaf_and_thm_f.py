#!/usr/bin/env python3
r"""
Exact zero-float verifier for Sweeps #100 (Erdős Problem #1052 — Mason Hargrave Zenodo 24713536):
  1. Elementary all-odd Catalan slice: 2^a + 1 = z^v (odd z >= 3, a >= 1, v >= 2) <=> (3, 3, 2).
  2. Unconditional resolution of Hargrave's unproved one-leaf-root equation (STATEMENT.md §6):
       2^a + 1 = 3^v * y,  y + 1 = 2^b * 3^c  (y >= 5 prime)  <=>  a in {2, 4, 5}.
  3. Unconditional twin TZ(3) one-leaf-root classification:
       3^e + 1 = 2^b * y,  y + 1 = 2^c * 3^d  (y >= 5 prime)  <=>  e in {2, 3}
     via 3^e + 5 = 2^k  =>  mod 64 (e = 11 mod 16)  =>  mod 17 (12 not in <2> mod 17).
  4. Unconditional TZ(5) one-leaf-root classification:
       5^e + 1 = 2^b * y,  y + 1 = 2^c * 5^d  (y >= 3, y != 5 prime)  <=>  (e, y) = (1, 3)
     via 5^e + 3 = 2^k  =>  mod 256 (e = 35 mod 64)  =>  mod 641 (519 not in <2> mod 641).
  5. Unconditional Pi={5} A-side one-leaf-root classification:
       2^a + 1 = 5^v * y,  y + 1 = 2^b * 5^c  (y >= 3, y != 5 prime)  <=>  (a, y) = (1, 3)
     via cyclotomic 2^(5m)+1 split (v >= 2) and mod 8 obstruction on 2^(a-1)+3 = 5^(c+1) (v = 1).
  6. Universal all-prime even-exponent one-leaf-root no-go: for every odd prime z > 3 and even e >= 2,
     z^e + 1 = 2^b * y, y + 1 = 2^c * z^d has ZERO solutions (even without primality on y).
  7. Exact algebraic verification of Hargrave's unrefereed [paper] Theorem F / Corollary F1 & R2 mass gap 477,
     plus exact sigma*(n) = 2n check for all 5 known unitary perfect numbers.
"""

from fractions import Fraction
import ast
import hashlib
import math
import pathlib
import sys


def ast_audit(path: str) -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(path).read_text(encoding="utf-8"))
    float_consts = 0
    float_calls = 0
    banned_imports = 0
    banned_mods = {"numpy", "scipy", "sympy", "mpmath", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                banned_imports += 1
    return float_consts, float_calls, banned_imports


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def strip_factor(n: int, p: int) -> tuple[int, int]:
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e, n


def verify_all_five_known_upns() -> list[tuple[str, int]]:
    # Each entry: (name, list of (p, e))
    known = [
        ("6", [(2, 1), (3, 1)]),
        ("60", [(2, 2), (3, 1), (5, 1)]),
        ("90", [(2, 1), (3, 2), (5, 1)]),
        ("87360", [(2, 6), (3, 1), (5, 1), (7, 1), (13, 1)]),
        (
            "Wall",
            [
                (2, 18), (3, 1), (5, 4), (7, 1), (11, 1), (13, 1),
                (19, 1), (37, 1), (79, 1), (109, 1), (157, 1), (313, 1),
            ],
        ),
    ]
    summary = []
    for name, pe in known:
        n = 1
        sigma_star = 1
        for p, e in pe:
            assert is_prime(p), f"Non-prime {p}"
            n *= p ** e
            sigma_star *= p ** e + 1
        assert sigma_star == 2 * n, f"UPN check failed for {name}"
        summary.append((name, n))
    return summary


def verify_catalan_slice() -> dict[str, int]:
    # Verify 2^a + 1 = z^v for odd z >= 3, v >= 2: unique solution (3, 3, 2)
    sols = []
    for a in range(1, 120):
        val = (1 << a) + 1
        for v in range(2, a + 2):
            # integer v-th root via binary search
            lo, hi = 1, 1 << ((a + v) // v + 1)
            while lo < hi:
                mid = (lo + hi) // 2
                if mid ** v < val:
                    lo = mid + 1
                else:
                    hi = mid
            if lo ** v == val and lo >= 3 and lo % 2 == 1:
                sols.append((a, lo, v))
    assert sols == [(3, 3, 2)], f"Unexpected Catalan slice solutions: {sols}"
    return {"checked_a_max": 119, "solutions": len(sols)}


def verify_one_leaf_2a_pi3() -> list[tuple[int, int, int, int, int]]:
    # Exhaustive check of 2^a + 1 = 3^v * y, y + 1 = 2^b * 3^c (y >= 5 prime) for a <= 600
    sols = []
    for a in range(1, 601):
        val = (1 << a) + 1
        v, y = strip_factor(val, 3)
        if y < 5:
            continue
        b, rem = strip_factor(y + 1, 2)
        c, rem2 = strip_factor(rem, 3)
        if rem2 == 1:
            # Verify primality of y
            if is_prime(y):
                sols.append((a, v, y, b, c))
    expected = [(2, 0, 5, 1, 1), (4, 0, 17, 1, 2), (5, 1, 11, 2, 1)]
    assert sols == expected, f"Mismatch for 2^a+1 Pi={{3}}: {sols}"
    # Also verify exact algebraic steps of the unconditional proof:
    # (1) For any odd m >= 1, (2^m + 1)(2^(2m) - 2^m + 1) = 2^(3m) + 1 and v_3(2^(2m) - 2^m + 1) = 1.
    for m in range(1, 60, 2):
        lhs = ((1 << m) + 1) * ((1 << (2 * m)) - (1 << m) + 1)
        assert lhs == (1 << (3 * m)) + 1
        v3_cof, _ = strip_factor((1 << (2 * m)) - (1 << m) + 1, 3)
        assert v3_cof == 1
    # (2) For m = 3 (a = 9), y = 19 has y + 1 = 20 divisible by 5 (not {2,3}-smooth).
    assert (1 << 9) + 1 == 27 * 19 and (19 + 1) % 5 == 0
    return sols


def verify_one_leaf_3e_pi3() -> dict[str, object]:
    # 3^e + 1 = 2^b * y, y + 1 = 2^c * 3^d (y >= 5 prime)
    # Proof obstruction for odd e, k >= 6 in 3^e + 5 = 2^k:
    # 1. ord_64(3) = 16; unique residue e mod 16 with 3^e + 5 = 0 mod 64 is e = 11 mod 16.
    assert pow(3, 16, 64) == 1
    assert all(pow(3, d, 64) != 1 for d in (1, 2, 4, 8))
    hits64 = [r for r in range(16) if (pow(3, r, 64) + 5) % 64 == 0]
    assert hits64 == [11], f"Unexpected hits64: {hits64}"
    # 2. Since 3^16 = 1 mod 17, e = 11 mod 16 => 3^e + 5 = 3^11 + 5 = 12 mod 17.
    assert pow(3, 16, 17) == 1
    rem17 = (pow(3, 11, 17) + 5) % 17
    assert rem17 == 12
    # 3. Powers of 2 mod 17 never equal 12 (ord_17(2) = 8, 12^8 = -1 mod 17).
    pow2_17 = sorted({pow(2, k, 17) for k in range(16)})
    assert pow2_17 == [1, 2, 4, 8, 9, 13, 15, 16]
    assert rem17 not in pow2_17
    assert pow(12, 8, 17) == 16  # quadratic non-residue witness!
    # 4. Small k <= 5 exhaustive check for 3^e + 5 = 2^k:
    small_3e5 = []
    for k in range(1, 6):
        rhs = (1 << k) - 5
        if rhs > 0:
            e, rem = strip_factor(rhs, 3)
            if rem == 1 and e >= 1:
                small_3e5.append((e, k))
    assert small_3e5 == [(1, 3), (3, 5)]
    # 5. Direct scan up to e <= 300:
    sols = []
    for e in range(1, 301):
        val = 3 ** e + 1
        b, y = strip_factor(val, 2)
        if y < 5:
            continue
        c, rem = strip_factor(y + 1, 2)
        d, rem2 = strip_factor(rem, 3)
        if rem2 == 1 and is_prime(y):
            sols.append((e, b, y, c, d))
    assert sols == [(2, 1, 5, 1, 1), (3, 2, 7, 3, 0)], f"Unexpected 3^e+1 sols: {sols}"
    return {"hits64": hits64, "rem17": rem17, "sols": sols}


def verify_one_leaf_5e_pi5() -> dict[str, object]:
    # 5^e + 1 = 2^b * y, y + 1 = 2^c * 5^d (y >= 3, y != 5 prime)
    # b = 1 always (5^e + 1 = 2 mod 4), d = 0 always (gcd(5^e + 3, 5) = 1), so 5^e + 3 = 2^(c+1).
    # Even e: 5^e + 3 = 4 mod 8 => c+1 = 2 => 5^e = 1 impossible.
    # Odd e, k >= 8: 256 | (5^e + 3) => e = 35 mod 64 (ord_256(5) = 64).
    assert pow(5, 64, 256) == 1
    assert pow(5, 32, 256) != 1
    hits256 = [r for r in range(64) if (pow(5, r, 256) + 3) % 256 == 0]
    assert hits256 == [35], f"Unexpected hits256: {hits256}"
    # Since 641 is prime and 5^64 = 1 mod 641 (ord_641(5) = 64) and ord_641(2) = 64:
    assert is_prime(641)
    assert pow(5, 64, 641) == 1
    assert pow(2, 64, 641) == 1
    rem641 = (pow(5, 35, 641) + 3) % 641
    assert rem641 == 519
    # Witness 519 not in <2> mod 641: since 2^64 = 1 mod 641, every element of <2> satisfies x^64 = 1 mod 641!
    pow519_64 = pow(519, 64, 641)
    assert pow519_64 != 1
    pow2_641 = {pow(2, k, 641) for k in range(64)}
    assert rem641 not in pow2_641
    # Small k <= 7 check for 5^e + 3 = 2^k:
    small_5e3 = []
    for k in range(1, 8):
        rhs = (1 << k) - 3
        if rhs > 0:
            e, rem = strip_factor(rhs, 5)
            if rem == 1 and e >= 1:
                small_5e3.append((e, k))
    assert small_5e3 == [(1, 3), (3, 7)]
    # Check e = 3 gives y = 63 = 9 * 7 (composite)
    assert (5 ** 3 + 1) // 2 == 63 and not is_prime(63)
    # Direct scan up to e <= 250:
    sols = []
    for e in range(1, 251):
        val = 5 ** e + 1
        b, y = strip_factor(val, 2)
        if y < 3 or y == 5:
            continue
        c, rem = strip_factor(y + 1, 2)
        d, rem2 = strip_factor(rem, 5)
        if rem2 == 1 and is_prime(y):
            sols.append((e, b, y, c, d))
    assert sols == [(1, 1, 3, 2, 0)], f"Unexpected 5^e+1 sols: {sols}"
    return {"hits256": hits256, "rem641": rem641, "pow519_64": pow519_64, "sols": sols}


def verify_one_leaf_2a_pi5() -> list[tuple[int, int, int, int, int]]:
    # 2^a + 1 = 5^v * y, y + 1 = 2^b * 5^c (y >= 3, y != 5 prime)
    # Check v >= 2 cyclotomic identity: 25 | (2^a+1) => a = 10 mod 20 => 5 | a, a = 5m with m even.
    hits25 = [r for r in range(20) if ((1 << r) + 1) % 25 == 0]
    assert hits25 == [10]
    for m in range(2, 40, 2):
        cof = (1 << (4 * m)) - (1 << (3 * m)) + (1 << (2 * m)) - (1 << m) + 1
        assert ((1 << m) + 1) * cof == (1 << (5 * m)) + 1
        if ((1 << m) + 1) % 5 == 0:
            v5_cof, _ = strip_factor(cof, 5)
            assert v5_cof == 1
    # Check m = 2 (a = 10): y = 41, y + 1 = 42 divisible by 3 and 7
    assert (1 << 10) + 1 == 25 * 41 and (41 + 1) == 42
    # Check v = 1 mod 8 obstruction: 2^(a-1) + 3 = 5^(c+1) impossible for a >= 4 since 5^k mod 8 in {1, 5} != 3
    assert {pow(5, k, 8) for k in range(1, 10)} == {1, 5}
    # Direct scan up to a <= 500:
    sols = []
    for a in range(1, 501):
        val = (1 << a) + 1
        v, y = strip_factor(val, 5)
        if y < 3 or y == 5:
            continue
        b, rem = strip_factor(y + 1, 2)
        c, rem2 = strip_factor(rem, 5)
        if rem2 == 1 and is_prime(y):
            sols.append((a, v, y, b, c))
    assert sols == [(1, 0, 3, 2, 0)], f"Unexpected 2^a+1 Pi={{5}} sols: {sols}"
    return sols


def verify_universal_even_e_nogo() -> int:
    # For EVERY odd prime z > 3 and EVERY even e >= 2:
    # z^e = 1 mod 8 => z^e + 1 = 2 mod 8 => b = 1 => y + 1 = (z^e + 3)/2 = 2 mod 4
    # and gcd(z^e + 3, z) = gcd(3, z) = 1 => y + 1 = 2^c * z^d forces d = 0 and c = 1 => z^e = 1 impossible!
    count = 0
    for z in range(5, 200, 2):
        if not is_prime(z):
            continue
        for e in range(2, 22, 2):
            val = z ** e + 1
            b, y = strip_factor(val, 2)
            assert b == 1
            c, rem = strip_factor(y + 1, 2)
            assert c == 1
            assert math.gcd(rem, z) == 1
            assert rem > 1  # cannot be 2^c * z^d!
            count += 1
    return count


def verify_theorem_f_and_r2_mass() -> dict[str, object]:
    # Hargrave residual/PROOFS.txt §2 Remark (mass):
    # S_core = {3, 5, 7, 19, 31, 223} has exact rho = 2^18 / 131347.
    core = [3, 5, 7, 19, 31, 223]
    rho = Fraction(1, 1)
    for p in core:
        assert is_prime(p)
        rho *= Fraction(p + 1, p)
    assert rho == Fraction(1 << 18, 131347), f"rho mismatch: {rho}"
    # Remaining budget: 2 / rho = 131347 / 131072 = 1 + 275 / 131072
    ratio = Fraction(2, 1) / rho
    assert ratio == Fraction(131347, 131072)
    assert ratio - 1 == Fraction(275, 131072)
    # 1 + 1/x < 1 + 275/131072  <=>  275 * x > 131072  <=>  x >= 477
    assert 275 * 476 < 131072 < 275 * 477
    # Corollary F2 (R1: p = 5): F_5 = {13, 7}, X_5 = (1 + 1/25)(1 + 1/13)(1 + 1/7) = 32/25, X_A * X_q = 25/16
    x5 = Fraction(26, 25) * Fraction(14, 13) * Fraction(8, 7)
    assert x5 == Fraction(32, 25)
    assert Fraction(2, 1) / x5 == Fraction(25, 16)
    return {
        "rho_num": rho.numerator,
        "rho_den": rho.denominator,
        "r2_min_prime": 477,
        "x5": str(x5),
    }


def main() -> None:
    fc, fcalls, bi = ast_audit(__file__)
    assert (fc, fcalls, bi) == (0, 0, 0), f"AST audit failed: {(fc, fcalls, bi)}"
    upns = verify_all_five_known_upns()
    cat = verify_catalan_slice()
    s_2a_3 = verify_one_leaf_2a_pi3()
    s_3e_3 = verify_one_leaf_3e_pi3()
    s_5e_5 = verify_one_leaf_5e_pi5()
    s_2a_5 = verify_one_leaf_2a_pi5()
    nogo_cnt = verify_universal_even_e_nogo()
    thmf = verify_theorem_f_and_r2_mass()

    lines = [
        f"AST_AUDIT: float_consts={fc} float_calls={fcalls} banned_imports={bi}",
        f"KNOWN_UPNS: {len(upns)} verified (6, 60, 90, 87360, Wall)",
        f"CATALAN_SLICE: {cat}",
        f"ONE_LEAF_2A_PI3: {s_2a_3}",
        f"ONE_LEAF_3E_PI3: {s_3e_3}",
        f"ONE_LEAF_5E_PI5: {s_5e_5}",
        f"ONE_LEAF_2A_PI5: {s_2a_5}",
        f"UNIVERSAL_EVEN_E_NOGO_CHECKS: {nogo_cnt}",
        f"THEOREM_F_AND_R2_MASS: {thmf}",
    ]
    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    for ln in lines:
        print(ln)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
