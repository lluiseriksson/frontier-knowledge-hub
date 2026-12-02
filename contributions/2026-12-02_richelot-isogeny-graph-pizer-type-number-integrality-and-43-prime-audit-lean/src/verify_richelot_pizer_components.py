r"""
verify_cb2_2612_01492.py
Zero-float pure-stdlib verifier for Hung Dang (arXiv:2612.01492),
"Connected components of the rational Richelot isogeny graph of superspecial abelian
surfaces over a prime field".

Audits from first principles (exact integer Gauss reduced binary quadratic forms):
  1. Computes exact class numbers h(D) for negative discriminants D < 0 by enumerating
     all primitive reduced binary quadratic forms a*x^2 + b*x*y + c*y^2 with b^2 - 4ac = D,
     |b| <= a <= c, b >= 0 when |b| = a or a = c, and gcd(a, b, c) = 1.
  2. Verifies Proposition `prop:pizer` for ALL 43 primes 7 <= p <= 199:
     - Exact divisibility 12 | h2p_num12 and identity h_{2,p} = p // 12 + (2 if p % 3 == 1 else 1).
     - Exact integrality and mod-8 classification of t_2 in {0, 1, 2}.
     - Exact integrality of t_p (h(-p) for p = 3 mod 8; h(-4p)/2 for p = 1 mod 4) and
       t_{2p} = h(-8p)/2 (verifying h(-4p) and h(-8p) are ALWAYS even for every prime p != 7 mod 8!).
     - Exact divisibility 4 | (h_{2,p} + t_2 + t_p + t_{2p}) for EVERY prime p != 7 mod 8
       in [7, 199], yielding integer T(2,p) >= 1.
  3. Verifies every explicit paper benchmark:
       T(2, 11) = 1, T(2, 13) = 2, T(2, 17) = 2, T(2, 19) = 2, T(2, 29) = 2,
       T(2, 131) = 5 (h_{2,131} = 11, t_2 = 1, t_p = h(-131) = 5, t_{2p} = h(-1048)/2 = 3),
     and verifies #Y_131 = 5 (class number h(-131) = 5, prime above 2 inert in Q(sqrt(-131))
     since -131 = 5 mod 8) -> 5 * 5 = 25 anisotropic components and 5 * (1 + 5) = 30 total.
"""

import ast
import hashlib
import math
import pathlib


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


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def class_number_neg_disc(D: int) -> int:
    """Exact primitive class number h(D) for D < 0, D = 0 or 1 (mod 4), via Gauss reduction."""
    assert D < 0 and (D % 4 in (0, 1))
    absD = -D
    # Max a satisfies 3*a^2 <= |D|
    max_a = math.isqrt(absD // 3)
    count = 0
    for a in range(1, max_a + 1):
        for b in range(-a, a + 1):
            num = b * b + absD
            denom = 4 * a
            if num % denom != 0:
                continue
            c = num // denom
            if c < a:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            if math.gcd(math.gcd(a, abs(b)), c) == 1:
                count += 1
    return count


def legendre_neg4(p: int) -> int:
    return 1 if p % 4 == 1 else -1


def legendre_neg3(p: int) -> int:
    return 1 if p % 3 == 1 else -1


def legendre_neg8(p: int) -> int:
    return 1 if p % 8 in (1, 3) else -1


def main() -> None:
    self_path = pathlib.Path(__file__).resolve()
    floats, bad_imp, bad_call = ast_audit(self_path)
    assert (floats, bad_imp, bad_call) == (0, 0, 0)

    primes = [p for p in range(7, 200) if is_prime(p)]
    assert len(primes) == 43

    non7_rows: list[tuple[int, int, int, int, int, int]] = []
    mod7_primes: list[int] = []

    for p in primes:
        # 1. Exact h_{2,p} integrality & closed form
        num12 = (p + 1) + 3 * (1 + legendre_neg4(p)) + 8 * (1 + legendre_neg3(p))
        assert num12 % 12 == 0
        h2p = num12 // 12
        h2p_closed = (p // 12) + (2 if p % 3 == 1 else 1)
        assert h2p == h2p_closed

        # 2. Exact t_2 integrality & mod-8 classification
        t2_num2 = (1 + legendre_neg4(p)) + (1 + legendre_neg8(p))
        assert t2_num2 % 2 == 0
        t2 = t2_num2 // 2
        expected_t2 = {1: 2, 3: 1, 5: 1, 7: 0}[p % 8]
        assert t2 == expected_t2

        if p % 8 == 7:
            mod7_primes.append(p)
            continue

        # 3. Exact t_p and t_{2p} from first-principles Gauss reduced forms
        if p % 8 == 3:
            tp = class_number_neg_disc(-p)
        else:
            assert p % 4 == 1
            h4p = class_number_neg_disc(-4 * p)
            assert h4p % 2 == 0
            tp = h4p // 2

        h8p = class_number_neg_disc(-8 * p)
        assert h8p % 2 == 0
        t2p = h8p // 2

        # 4. Exact Pizer type-number integrality: 4 | (h_{2,p} + t_2 + t_p + t_{2p})
        total4 = h2p + t2 + tp + t2p
        assert total4 % 4 == 0, f"Pizer integrality failed at p={p}"
        T = total4 // 4
        assert T >= 1
        non7_rows.append((p, h2p, t2, tp, t2p, T))

    by_p = {row[0]: row for row in non7_rows}
    # Verify exact paper benchmarks
    assert by_p[11] == (11, 1, 1, 1, 1, 1)
    assert by_p[13] == (13, 3, 1, 1, 3, 2)
    assert by_p[17] == (17, 2, 2, 2, 2, 2)
    assert by_p[19] == (19, 3, 1, 1, 3, 2)
    assert by_p[29] == (29, 3, 1, 3, 1, 2)
    assert by_p[131] == (131, 11, 1, 5, 3, 5)

    # Check p = 131 component counts: -131 = 5 (mod 8) => 2 is inert in Q(sqrt(-131)) => #Y_131 = h(-131) = 5
    h_neg131 = class_number_neg_disc(-131)
    assert h_neg131 == 5 and (-131) % 8 == 5
    y_131 = h_neg131
    assert y_131 * by_p[131][5] == 25
    assert y_131 * (1 + by_p[131][5]) == 30

    payload = (
        f"PRIMES={len(primes)}|NON7={len(non7_rows)}|MOD7={len(mod7_primes)}|"
        f"BENCH={by_p[11][5]},{by_p[13][5]},{by_p[17][5]},{by_p[19][5]},{by_p[29][5]},{by_p[131][5]}|"
        f"P199={by_p[197]}"
    )
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imp}/{bad_call}")
    print(f"PRIMES_AUDITED: 7..199 ({len(primes)} primes: {len(non7_rows)} with p!=7 mod 8, {len(mod7_primes)} with p=7 mod 8)")
    print(f"PAPER_BENCHMARKS: T(2,11)=1 T(2,13)=2 T(2,17)=2 T(2,19)=2 T(2,29)=2 T(2,131)=5 (#C_an=25, total=30)")
    print(f"MAX_T_IN_RANGE: p=197 -> T(2,197)={by_p[197][5]} (h={by_p[197][1]}, t2={by_p[197][2]}, tp={by_p[197][3]}, t2p={by_p[197][4]})")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
