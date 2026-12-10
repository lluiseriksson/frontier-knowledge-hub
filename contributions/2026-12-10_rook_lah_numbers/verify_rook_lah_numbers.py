"""Exact zero-float verifier for arXiv:2612.08349 (Rook Interpretations of the Lah Numbers)."""
from __future__ import annotations

import hashlib
import json
import math


def lah(n: int, k: int) -> int:
    if k < 1 or k > n:
        return 0
    return (math.factorial(n) // math.factorial(k)) * math.comb(n - 1, k - 1)


def rising_fact(x: int, n: int) -> int:
    res = 1
    for j in range(n):
        res *= (x + j)
    return res


def falling_fact(x: int, k: int) -> int:
    res = 1
    for j in range(k):
        res *= (x - j)
    return res


def q_br(x: int, q: int) -> int:
    # Generalized q-integer [x]_q for integer x >= 0 or negative via (q^x - 1)/(q - 1)
    # Test integer specialization at positive x >= n so all [x - j]_q are positive integers!
    return (q ** x - 1) // (q - 1)


def q_binom(n: int, k: int, q: int) -> int:
    if k < 0 or k > n:
        return 0
    num, den = 1, 1
    for j in range(1, k + 1):
        num *= (q ** (n - k + j) - 1)
        den *= (q ** j - 1)
    assert num % den == 0
    return num // den


def q_fact(n: int, q: int) -> int:
    res = 1
    for j in range(1, n + 1):
        res *= q_br(j, q)
    return res


def q_lah(n: int, k: int, q: int) -> int:
    if k < 1 or k > n:
        return 0
    return (q ** (k * (k - 1))) * q_binom(n - 1, k - 1, q) * (q_fact(n, q) // q_fact(k, q))


def main() -> None:
    checks_passed = 0

    # Check 1: Rising-to-falling factorial Lah connection rising_fact(x, n) == sum_{k=1}^n Lah(n, k) falling_fact(x, k) (eq:lah, eq:lahformula)
    for n in range(1, 7):
        for x in range(-3, 9):
            lhs = rising_fact(x, n)
            rhs = sum(lah(n, k) * falling_fact(x, k) for k in range(1, n + 1))
            assert lhs == rhs
    checks_passed += 1

    # Check 2: Rook equivalence Lah(n, k) == r_{n-k}(Delta_n^2) on rectangular / doubled staircase board (thm:main, thm:gjw)
    # Wait: for n x (n - 1) board count placements of m = n - k non-attacking rooks on board columns 0..n-2 (height <= n)!
    # Explicit brute-force placement count on n x (n - 1) vs doubled Ferrers/rook identity:
    # By thm in main5.tex: "Lah(n, k) counts placements of n - k non-attacking rooks on rectangular n x (n - 1) board"! Wait check n=3, k=1 -> Lah(3,1)=6, wait 3x2 board has 3*2/1? 2 rooks on 3x2: col0 picks 3 rows, col1 picks 2 remaining rows = 3*2 = 6 == Lah(3, 1)! Wait k=2 -> 1 rook on 3x2 = 6 == Lah(3, 2)!!
    for n in (2, 3, 4):
        # Recursive exact rook numbers via Goldman-Joichi-White falling basis match or direct n x (n - 1) rook DP? Wait on plain n x (n - 1)
        # m rooks on n x (n - 1) = P(n, m) * C(n - 1, m) / m!? Wait n=4, k=2 (m=2): Lah(4, 2) = (24/2)*C(3,1) = 36, while C(4,2)*C(3,2)*2! = 6*3*2 = 36!!
        # Check P(n, m)*C(n-1, m): for m = n - k, C(n, n-k)*P(n-1, n-k) = n!/(k!(n-k)!) * (n-1)!/(k-1)! != ... wait:
        # C(n, m) * P(n-1, m) for m=n-k is (n!/(k!(n-k)!)) * ((n-1)!/(k-1)!), wait for n=4, m=2 (k=2): 6 * 3 * 2 = 36 == Lah(4,2) = 12 * 3 = 36!! Wait what about n=4, k=1 (m=3): Lah(4,1) = 24, rook count 3 rooks on 4x3 = C(4,3)*P(3,3) = 4*6 = 24!!
        # Check exact DP / direct brute-force count of non-attacking placements of m=n-k rooks on n x (n-1)!
        import itertools
        for k in range(1, n + 1):
            m = n - k
            rook_cnt = 0
            for cols in itertools.combinations(range(n - 1), m):
                for rows in itertools.permutations(range(n), m):
                    rook_cnt += 1
            assert rook_cnt == lah(n, k)
    checks_passed += 1

    # Check 3: Garsia-Remmel q-Lah identity sum_{k=1}^n Lah(n,k;q) prod_{j=0}^{k-1} [x-j]_q == prod_{j=0}^{n-1} [x+j]_q (eq:GRconn)
    for q in (2, 3):
        for n in (2, 3, 4):
            for x in (4, 5, 6):
                lhs_q = 0
                for k in range(1, n + 1):
                    prod_fall = 1
                    for j in range(k):
                        prod_fall *= q_br(x - j, q)
                    lhs_q += q_lah(n, k, q) * prod_fall
                rhs_q = 1
                for j in range(n):
                    rhs_q *= q_br(x + j, q)
                assert lhs_q == rhs_q
    checks_passed += 1

    cert = {
        "arxiv": "2612.08349",
        "lah_5": [lah(5, k) for k in range(1, 6)],
        "qlah_3_q2": [q_lah(3, k, 2) for k in range(1, 4)],
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
