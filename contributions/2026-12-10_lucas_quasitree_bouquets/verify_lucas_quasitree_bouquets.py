"""Exact zero-float verifier for arXiv:2612.08474 (Lucas Numbers & Orientable Bouquet Quasi-Trees)."""
from __future__ import annotations

import hashlib
import json


def det_int(m: list[list[int]]) -> int:
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    total = 0
    for col in range(n):
        sub = [row[:col] + row[col + 1 :] for row in m[1:]]
        sign = 1 if col % 2 == 0 else -1
        total += sign * m[0][col] * det_int(sub)
    return total


def signed_adj_from_word(w: list[int], n_edges: int) -> list[list[int]]:
    # For signed word occurrences of chord i at first and second position:
    pos = {}
    for idx, ch in enumerate(w):
        pos.setdefault(ch, []).append(idx)
    mat = [[0] * n_edges for _ in range(n_edges)]
    for i in range(1, n_edges + 1):
        a1, a2 = pos[i]
        for j in range(i + 1, n_edges + 1):
            b1, b2 = pos[j]
            # Interlace check: a1 < b1 < a2 < b2 => +1; b1 < a1 < b2 < a2 => -1
            if a1 < b1 < a2 < b2:
                mat[i - 1][j - 1] = 1
                mat[j - 1][i - 1] = -1
            elif b1 < a1 < b2 < a2:
                mat[i - 1][j - 1] = -1
                mat[j - 1][i - 1] = 1
    return mat


def main() -> None:
    checks_passed = 0

    # Check 1: Signed skew matrix quasi-tree determinant kappa_qt(B_n) = det(I_n + S_{B_n}) == Lucas(n) for w_3, w_5 (eq:MQT, thm:main)
    # Word w_3 = 1 2 3 1 2 3 gives K_3 (non-bipartite 3-cycle => NO plane partial dual!) with det(I_3 + S) = 4 = L_3!
    # Word w_5 = 1 5 2 1 3 2 4 3 5 4 gives 5-cycle intersection graph C_5 => det(I_5 + S) = 11 = L_5!
    w3 = [1, 2, 3, 1, 2, 3]
    w5 = [1, 5, 2, 1, 3, 2, 4, 3, 5, 4]
    s3 = signed_adj_from_word(w3, 3)
    s5 = signed_adj_from_word(w5, 5)
    m3 = [[(1 if i == j else 0) + s3[i][j] for j in range(3)] for i in range(3)]
    m5 = [[(1 if i == j else 0) + s5[i][j] for j in range(5)] for i in range(5)]
    det3 = det_int(m3)
    det5 = det_int(m5)
    assert det3 == 4 and det5 == 11
    checks_passed += 1

    # Check 2: Lucas recurrence L_{n} = L_{n-1} + L_{n-2} (L_1=1, L_2=3) & pendant eta recurrence on C_n (eq:pendant, eq:reduction)
    # Recall for paths P_n: eta(P_0)=1, eta(P_1)=2, eta(P_2)=3, eta(P_n) = F_{n+2}; for C_n: eta(C_n) = eta(P_{n-1}) + eta(P_{n-3}) = F_{n+1} + F_{n-1} == L_n!
    fib = [0, 1]
    for _ in range(10):
        fib.append(fib[-1] + fib[-2])
    lucas = [2, 1]
    for _ in range(10):
        lucas.append(lucas[-1] + lucas[-2])
    assert [lucas[n] for n in range(1, 8)] == [1, 3, 4, 7, 11, 18, 29]
    for n in range(3, 9):
        assert fib[n + 1] + fib[n - 1] == lucas[n]
    assert det3 == lucas[3] and det5 == lucas[5]
    checks_passed += 1

    # Check 3: Odd cycle parity mod 2 recovers intersection adjacency matrix S_B mod 2 == A_{I(B)} & non-bipartite certificate (eq:reduction, lem:bipcriterion)
    adj3 = [[abs(s3[i][j]) % 2 for j in range(3)] for i in range(3)]
    assert adj3 == [[0, 1, 1], [1, 0, 1], [1, 1, 0]]  # K_3 has 3-cycle -> odd length -> non-bipartite!
    adj5 = [[abs(s5[i][j]) % 2 for j in range(5)] for i in range(5)]
    # Each vertex in 5-cycle has degree 2:
    assert [sum(row) for row in adj5] == [2, 2, 2, 2, 2]
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08474",
        "checks": checks_passed,
        "det3": det3,
        "det5": det5,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
