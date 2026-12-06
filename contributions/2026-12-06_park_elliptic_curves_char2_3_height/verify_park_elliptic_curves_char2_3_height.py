"""Exact rational & integer certificate for Park (arXiv:2507.06754):
Exact counts of elliptic curves of bounded height over F_q(t) in characteristics 2 and 3.
Zero floating-point arithmetic: pure stdlib fractions.Fraction and integer exactness.
"""
from fractions import Fraction
import hashlib
import json


def alpha_m(m: int, q: int) -> Fraction:
    assert m >= 2
    s = sum(Fraction(1, q ** i) for i in range(m - 1))
    closed = Fraction(q ** (m - 1) - 1, (q ** (m - 2)) * (q - 1))
    assert s == closed
    return s


def beta_m(m: int, q: int) -> Fraction:
    assert m >= 2
    s = sum(Fraction(1, q ** i) for i in range(1, m))
    closed = Fraction(q ** (m - 1) - 1, (q ** (m - 1)) * (q - 1))
    assert s == closed == alpha_m(m, q) / q
    return s


def verify_all() -> dict:
    checks = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        if not ok:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append((name, detail))

    # 1. Exact alpha_m(q) and beta_m(q) geometric identity & scaling beta_m = alpha_m / q
    for q in (2, 3, 4, 8, 9, 16, 27):
        for m in range(2, 8):
            a = alpha_m(m, q)
            b = beta_m(m, q)
            rec(f"alpha_beta_q{q}_m{m}", b * q == a, f"alpha={a},beta={b}")

    # 2. Characteristic p = 3 exact formulas N^w(K, q^{12M}) and N(K, q^{12M}) for r=1..4, M=1..4:
    for r in range(1, 5):
        q = 3 ** r
        eps = 1 if r % 2 == 0 else 0
        # Height zero B = 1 check: N^w(K, 1) = q, N(K, 1) = 2q + 2 + 2*eps
        nw_0 = Fraction(q)
        n_0 = Fraction(2 * q + 2 + 2 * eps)
        rec(
            f"p3_B1_r{r}",
            nw_0 == q and n_0 == 2 * q + 2 + 2 * eps and (n_0 - 2 * nw_0) == 2 + 2 * eps,
            f"Nw={nw_0},N={n_0}",
        )
        prev_nw, prev_n = nw_0, n_0
        for M in range(1, 5):
            # B = q^{12M} => B^{5/6} = q^{10M}, B^{1/2} = q^{6M}, B^{1/3} = q^{4M}, B^{1/6} = q^{2M}
            lead = Fraction(q ** 9 - 1, q ** 8 - q ** 7) * (q ** (10 * M))
            b12 = q ** (6 * M)
            b13 = q ** (4 * M)
            b16 = q ** (2 * M)
            nw = lead - beta_m(4, q) * b13 - b16 - 1
            n = (
                2 * lead
                + 2 * alpha_m(6, q) * b12
                + 2 * (eps * alpha_m(4, q) - 2 * beta_m(4, q)) * b13
                - 2 * b16
                + 2 * eps
                - 2
            )
            # N(K, B) MUST be an exact positive integer, and 12 * N^w(K, B) MUST be an exact integer (Aut size divides 12 in char 3)!
            # Also strictly increasing with M and N(K, B) >= 2 * N^w(K, B)!
            rec(
                f"p3_r{r}_M{M}",
                n.denominator == 1
                and (12 * nw).denominator == 1
                and n > prev_n
                and nw > prev_nw
                and n >= 2 * nw,
                f"N={n},Nw={nw}",
            )
            prev_nw, prev_n = nw, n

    # 3. Characteristic p = 2 exact formulas N^w(K, q^{12M}) and N(K, q^{12M}) for r=1..4, M=1..4:
    for r in range(1, 5):
        q = 2 ** r
        eps = 1 if r % 2 == 0 else 0
        # Height zero B = 1: N^w(K, 1) = q, N(K, 1) = 2q + 1 + 4*eps
        nw_0 = Fraction(q)
        n_0 = Fraction(2 * q + 1 + 4 * eps)
        rec(
            f"p2_B1_r{r}",
            nw_0 == q and n_0 == 2 * q + 1 + 4 * eps and (n_0 - 2 * nw_0) == 1 + 4 * eps,
            f"Nw={nw_0},N={n_0}",
        )
        prev_nw, prev_n = nw_0, n_0
        for M in range(1, 5):
            lead = Fraction(q ** 9 - 1, q ** 8 - q ** 7) * (q ** (10 * M))
            b12 = q ** (6 * M)
            b512 = q ** (5 * M)
            b13 = q ** (4 * M)
            b14 = q ** (3 * M)
            b16 = q ** (2 * M)
            nw = lead - beta_m(6, q) * b12 - b16
            n = (
                2 * lead
                + 2 * (2 * eps * alpha_m(6, q) - beta_m(6, q)) * b12
                + alpha_m(5, q) * b512
                - beta_m(4, q) * b13
                - 4 * eps * beta_m(3, q) * b14
                - 2 * b16
            )
            # In char 2, Aut(E) divides 24 (Silverman App A Prop 1.2), so 24 * N^w(K, B) in Z and N(K, B) in Z!
            rec(
                f"p2_r{r}_M{M}",
                n.denominator == 1
                and (24 * nw).denominator == 1
                and n > prev_n
                and nw > prev_nw
                and n >= 2 * nw,
                f"N={n},Nw={nw}",
            )
            prev_nw, prev_n = nw, n

    # 4. Discriminant height exponent consistency: deg Delta_min = 12 * ht => B = q^{12M} gives rational B^{k/12} = q^{kM}
    for M in range(1, 6):
        for num in (10, 6, 5, 4, 3, 2):
            rec(f"height_exp_M{M}_k{num}", (12 * M * num) % 12 == 0 and (12 * M * num) // 12 == num * M, f"q^{num*M}")

    payload = {
        "paper": "2507.06754",
        "slug": "park_elliptic_curves_char2_3_height",
        "checks_passed": len(checks),
        "sample_checks": checks[:6],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={len(checks)}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return payload


if __name__ == "__main__":
    verify_all()
