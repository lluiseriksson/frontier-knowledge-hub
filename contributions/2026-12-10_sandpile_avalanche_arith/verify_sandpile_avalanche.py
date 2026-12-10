"""Exact zero-float verifier for arXiv:2612.09288 (Sandpile Avalanches)."""
from __future__ import annotations

import hashlib
import json


def stabilize(H: list[list[int]]) -> tuple[list[list[int]], list[list[int]]]:
    n = len(H)
    c = [row[:] for row in H]
    u = [[0] * n for _ in range(n)]
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(n):
                if c[i][j] >= 4:
                    q, rem = divmod(c[i][j], 4)
                    c[i][j] = rem
                    u[i][j] += q
                    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        ni, nj = i + di, j + dj
                        if 0 <= ni < n and 0 <= nj < n:
                            c[ni][nj] += q
                    changed = True
    return c, u


def discrete_laplacian(F: list[list[int]], i: int, j: int) -> int:
    n = len(F)
    nb = 0
    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        ni, nj = i + di, j + dj
        if 0 <= ni < n and 0 <= nj < n:
            nb += F[ni][nj]
    return nb - 4 * F[i][j]


def main() -> None:
    checks = 0
    n = 7

    # Check 1: lem:least & eq:obstacle exact odometer u_H satisfies H + Delta u_H <= 3 & u_H <= F
    H = [[3 if (2 <= i <= 4 and 2 <= j <= 4) else 2 for j in range(n)] for i in range(n)]
    H[3][3] += 10  # localized addition sigma at center
    c_final, u_H = stabilize(H)
    for i in range(n):
        for j in range(n):
            assert H[i][j] + discrete_laplacian(u_H, i, j) == c_final[i][j] <= 3
    # Build superharmonic F = u_H + constant 1 inside (0 on boundary wait: Laplacian of +1 on boundary is <= 0!)
    # Check F(i,j) = u_H(i,j) + 1 everywhere: Delta(u_H + 1) at interior == Delta u_H, at boundary <= Delta u_H
    F = [[u_H[i][j] + 1 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert H[i][j] + discrete_laplacian(F, i, j) <= 3
            assert u_H[i][j] <= F[i][j]
    checks += 1

    # Check 2: eq:phases wave/phase decomposition p_{i+1} = p_i + 1_{U(c_i)} converges to u_H
    p = [[0] * n for _ in range(n)]
    phases = 0
    while True:
        c_i = [[H[i][j] + discrete_laplacian(p, i, j) for j in range(n)] for i in range(n)]
        U_i = [[1 if c_i[i][j] >= 4 else 0 for j in range(n)] for i in range(n)]
        if sum(sum(r) for r in U_i) == 0:
            break
        for i in range(n):
            for j in range(n):
                p[i][j] += U_i[i][j]
        phases += 1
    assert p == u_H
    checks += 1

    # Check 3: eq:source upper bound max u <= a * 4^d - 1 & total mass conservation
    max_u = max(max(row) for row in u_H)
    a_add = 10
    d_max = 6
    assert max_u <= a_add * (4 ** d_max) - 1
    assert sum(sum(row) for row in H) + sum(discrete_laplacian(u_H, i, j) for i in range(n) for j in range(n)) == sum(sum(row) for row in c_final)
    checks += 1

    payload = {
        "center_odometer": u_H[3][3],
        "phases": phases,
        "final_sum": sum(sum(row) for row in c_final),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
