"""Exact-Q verifier for arXiv:2612.10474 (Beyond the Natural Range of Unambiguous-SAT)."""
from __future__ import annotations

import hashlib
import json
import math


def check_precise_cnf_clause_thresholds() -> dict:
    # Verify exact binomial sums m(n), f(n), g(n), q(n) against closed forms for n = 1..8!
    # m(n) = sum_{i=1}^n 2^i binom(n,i) == 3^n - 1
    # f(n) = m(n) - sum_{i=1}^n binom(n,i) == 3^n - 2^n
    # g(n) = f(n) - sum_{i=0}^{n-1} binom(n-1,i) == 3^n - 2^n - 2^(n-1)
    # q(n) = 3^(n-1) - 2^(n-1)
    rows = {}
    for n in range(1, 9):
        m_n = sum((2 ** i) * math.comb(n, i) for i in range(1, n + 1))
        sum_binom = sum(math.comb(n, i) for i in range(1, n + 1))
        f_n = m_n - sum_binom
        half_sum = sum(math.comb(n - 1, i) for i in range(n))
        g_n = f_n - half_sum
        q_n = (3 ** (n - 1)) - (2 ** (n - 1))
        assert m_n == 3 ** n - 1
        assert f_n == 3 ** n - 2 ** n
        assert g_n == 3 ** n - 2 ** n - 2 ** (n - 1)
        assert f_n - g_n == half_sum == 2 ** (n - 1)
        assert g_n == 3 * q_n
        rows[str(n)] = {"m": m_n, "f": f_n, "g": g_n, "q": q_n}
    return {"checked_n": 8, "n5_g": rows["5"]["g"]}


def check_literal_occurrence_lower_bound() -> dict:
    # From eq: occ_F(x) >= 3^(n-1) - (f(n) - M) > 3^(n-1) - 2^(n-1) = q(n) whenever M > g(n)
    # Verify for n = 4: f(4) = 81 - 16 = 65, g(4) = 65 - 8 = 57, q(4) = 27 - 8 = 19
    n = 4
    f_n = 3 ** n - 2 ** n
    g_n = f_n - 2 ** (n - 1)
    q_n = 3 ** (n - 1) - 2 ** (n - 1)
    for M in range(g_n + 1, f_n + 1):
        lb = 3 ** (n - 1) - (f_n - M)
        assert lb > q_n
    return {"n4_f": f_n, "n4_g": g_n, "n4_q": q_n}


def check_total_2exp_3exp_ordering() -> dict:
    # Exact strict chain 0 < q(n) < g(n) < f(n) < m(n) for every n >= 2
    for n in range(2, 10):
        q_n = 3 ** (n - 1) - 2 ** (n - 1)
        g_n = 3 ** n - 2 ** n - 2 ** (n - 1)
        f_n = 3 ** n - 2 ** n
        m_n = 3 ** n - 1
        assert 0 < q_n < g_n < f_n < m_n
    return {"verified_up_to_n": 9}


def main() -> None:
    c1 = check_precise_cnf_clause_thresholds()
    c2 = check_literal_occurrence_lower_bound()
    c3 = check_total_2exp_3exp_ordering()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
