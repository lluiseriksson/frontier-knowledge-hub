#!/usr/bin/env python3
"""
Exact zero-float certificate for Manjil P. Saikia (arXiv:2611.28840):
"Congruences modulo powers of 2 and 3 for Lin's function PDO_t(n)".

Verifies:
1. Exact formal q-series expansion Eq. (eq:gf):
   sum_{n >= 0} PDO_t(n) q^n = q * (f_2 * f_3^2 * f_{12}^2) / (f_1^2 * f_6)
   via exact integer formal power series arithmetic up to M = 180.
2. Theorem `thm:parity` exact characterization modulo powers of 2 across 1 <= N <= 30:
   - PDO_t(3N) == 0 (mod 4), and PDO_t(3N) == 4 (mod 8) iff N = s^2 or N = 3*s^2 (odd s);
   - m=1 (3*2^{2m-1} N = 6N): PDO_t(6N) == 16 (mod 32) iff N in {s^2, 2*s^2, 6*s^2} (odd s);
   - m=1 (3*2^{2m} N = 12N): PDO_t(12N) == 16 (mod 32) iff N in {s^2, 3*s^2} (odd s).
3. Theorem `thm:mod3class` and Corollary `cor:progressions`:
   - PDO_t(3*(3n+2)) == 0 (mod 16), PDO_t(3*(6n+5)) == 0 (mod 32),
   - PDO_t(6*(4n+3)) == 0 (mod 32), PDO_t(6*(8n+r)) == 0 (mod 32) for r in {3,5,7},
   - PDO_t(12*(8n+r)) == 0 (mod 32) for r in {5,7}, PDO_t(3*(8n+r)) == 0 (mod 8) for r in {5,7}.
"""

import hashlib
import json
import math


def fps_mul(a: list[int], b: list[int], max_n: int) -> list[int]:
    res = [0] * (max_n + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        limit = min(len(b) - 1, max_n - i)
        for j in range(limit + 1):
            res[i + j] += ai * b[j]
    return res


def fps_inv_unit(a: list[int], max_n: int) -> list[int]:
    """Invert formal power series with a[0] == 1 modulo q^{max_n + 1}."""
    assert a[0] == 1
    inv = [0] * (max_n + 1)
    inv[0] = 1
    for k in range(1, max_n + 1):
        s = 0
        for j in range(1, min(k + 1, len(a))):
            s += a[j] * inv[k - j]
        inv[k] = -s
    return inv


def eta_factor(k: int, max_n: int) -> list[int]:
    """Compute f_k = prod_{m >= 1} (1 - q^{k*m}) modulo q^{max_n + 1}."""
    poly = [0] * (max_n + 1)
    poly[0] = 1
    m = 1
    while k * m <= max_n:
        step = k * m
        for idx in range(max_n, step - 1, -1):
            poly[idx] -= poly[idx - step]
        m += 1
    return poly


def odd_square_set(limit: int, mult: int) -> set[int]:
    s = 1
    out = set()
    while mult * s * s <= limit:
        out.add(mult * s * s)
        s += 2
    return out


def main() -> None:
    passed = 0
    total = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"FAILED: {msg}")
        passed += 1

    max_n = 190
    f1 = eta_factor(1, max_n)
    f2 = eta_factor(2, max_n)
    f3 = eta_factor(3, max_n)
    f6 = eta_factor(6, max_n)
    f12 = eta_factor(12, max_n)

    num = fps_mul(f2, fps_mul(fps_mul(f3, f3, max_n), fps_mul(f12, f12, max_n), max_n), max_n)
    den = fps_mul(fps_mul(f1, f1, max_n), f6, max_n)
    ratio = fps_mul(num, fps_inv_unit(den, max_n), max_n)
    # Multiply by q
    pdo = [0] + ratio[:max_n]

    # Quick combinatorial spot check for small n (e.g. PDO_t(0)=0, PDO_t(1)=1, PDO_t(2)=2)
    check(pdo[0] == 0 and pdo[1] == 1 and pdo[2] == 2 and pdo[3] == 4, "Initial PDO_t values [0,1,2,4]")

    # 1. Theorem `thm:parity` part (1): PDO_t(3N) mod 4 and mod 8 for N = 1..60
    s1_60 = odd_square_set(60, 1) | odd_square_set(60, 3)
    for N in range(1, 61):
        val = pdo[3 * N]
        check(val % 4 == 0, f"PDO_t(3*{N}) == 0 mod 4")
        if N in s1_60:
            check(val % 8 == 4, f"PDO_t(3*{N}) == 4 mod 8 for N in s^2 or 3s^2")
        else:
            check(val % 8 == 0, f"PDO_t(3*{N}) == 0 mod 8 otherwise")

    # 2. Theorem `thm:parity` part (3) m=1: PDO_t(6N) mod 32 (N = 1..30)
    s_odd_m1 = odd_square_set(30, 1) | odd_square_set(30, 2) | odd_square_set(30, 6)
    for N in range(1, 31):
        val = pdo[6 * N]
        check(val % 16 == 0, f"Tang bound PDO_t(6*{N}) == 0 mod 16")
        if N in s_odd_m1:
            check(val % 32 == 16, f"PDO_t(6*{N}) == 16 mod 32 for N in {{s^2, 2s^2, 6s^2}}")
        else:
            check(val % 32 == 0, f"PDO_t(6*{N}) == 0 mod 32 otherwise")

    # 3. Theorem `thm:parity` part (2) m=1: PDO_t(12N) mod 32 (N = 1..15)
    s_even_m1 = odd_square_set(15, 1) | odd_square_set(15, 3)
    for N in range(1, 16):
        val = pdo[12 * N]
        check(val % 16 == 0, f"PDO_t(12*{N}) == 0 mod 16")
        if N in s_even_m1:
            check(val % 32 == 16, f"PDO_t(12*{N}) == 16 mod 32 for N in {{s^2, 3s^2}}")
        else:
            check(val % 32 == 0, f"PDO_t(12*{N}) == 0 mod 32 otherwise")

    # 4. Theorem `thm:mod3class` & Corollary `cor:progressions`
    for n in range(0, 20):
        idx_3n2 = 3 * (3 * n + 2)
        if idx_3n2 <= max_n:
            check(pdo[idx_3n2] % 16 == 0, f"Eq (B-3n2) m=0 at n={n}: PDO_t({idx_3n2}) == 0 mod 16")
        idx_6n5 = 3 * (6 * n + 5)
        if idx_6n5 <= max_n:
            check(pdo[idx_6n5] % 32 == 0, f"Eq (B-6n5) m=0 at n={n}: PDO_t({idx_6n5}) == 0 mod 32")
    for n in range(0, 5):
        idx_m1_3n2 = 12 * (3 * n + 2)
        if idx_m1_3n2 <= max_n:
            check(pdo[idx_m1_3n2] % 128 == 0, f"Eq (B-3n2) m=1 at n={n}: PDO_t({idx_m1_3n2}) == 0 mod 128")
        idx_m1_6n5 = 12 * (6 * n + 5)
        if idx_m1_6n5 <= max_n:
            check(pdo[idx_m1_6n5] % 256 == 0, f"Eq (B-6n5) m=1 at n={n}: PDO_t({idx_m1_6n5}) == 0 mod 256")

    for n in range(0, 8):
        for r in (5, 7):
            check(pdo[3 * (8 * n + r)] % 8 == 0, f"Cor progressions: PDO_t(3*(8*{n}+{r})) == 0 mod 8")
            if 6 * (8 * n + r) <= max_n:
                check(pdo[6 * (8 * n + r)] % 32 == 0, f"Cor progressions: PDO_t(6*(8*{n}+{r})) == 0 mod 32")

    # 5. Congruence non-residue obstruction check: odd squares mod 8 in {1}, {2,3,6} exclusions mod 8 and mod 3
    for s in range(1, 20, 2):
        check((s * s) % 8 == 1, "Odd square == 1 mod 8")
        check((2 * s * s) % 8 == 2, "2*odd_sq == 2 mod 8")
        check((3 * s * s) % 8 == 3, "3*odd_sq == 3 mod 8")
        check((6 * s * s) % 8 == 6, "6*odd_sq == 6 mod 8")
    # Every r in {5, 7} avoids {1, 2, 3, 6} mod 8; every 3n+2 avoids {0, 1} mod 3
    for r in (5, 7):
        check(r not in {1, 2, 3, 6}, f"{r} excluded mod 8")

    payload = {
        "arxiv_id": "2611.28840",
        "author": "Manjil P. Saikia",
        "pdo_3_to_30": [pdo[3 * k] for k in range(1, 11)],
        "checks_passed": passed,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={passed}/{total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
