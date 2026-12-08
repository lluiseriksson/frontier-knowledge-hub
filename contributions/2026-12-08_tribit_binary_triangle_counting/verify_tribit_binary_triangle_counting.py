"""Zero-float exact verification for arXiv:2612.11591 (TriBIT Triangle Counting)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def make_kn(n: int) -> list[list[int]]:
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def full_sum(adj: list[list[int]]) -> int:
    n = len(adj)
    return sum(
        adj[i][j] * adj[j][k] * adj[i][k]
        for i in range(n)
        for j in range(n)
        for k in range(n)
    )


def ordered_sum(adj: list[list[int]]) -> int:
    n = len(adj)
    return sum(
        adj[i][j] * adj[j][k] * adj[i][k]
        for i in range(n)
        for j in range(i + 1, n)
        for k in range(j + 1, n)
    )


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for n in range(1, 10):
        kn = make_kn(n)
        fs = full_sum(kn)
        os_cnt = ordered_sum(kn)
        expected = n * (n - 1) * (n - 2) // 6
        assert fs == 6 * os_cnt
        assert os_cnt == expected
        assert Fraction(fs, 6) == Fraction(expected, 1)
        checks += 1
        certs.append({"n": str(n), "tc": str(os_cnt)})

    # Symmetric zero-diagonal sparse graph on n = 64 matching 32-bit TCU block tiling
    n64 = 64
    adj = [[0] * n64 for _ in range(n64)]
    for i in range(n64):
        for j in range(i + 1, n64):
            if ((i * 7 + j * 13) % 5) in (0, 1):
                adj[i][j] = 1
                adj[j][i] = 1

    # Full triple sum / 6 vs 32-bit upper-block decomposition
    fs64 = full_sum(adj)
    os64 = ordered_sum(adj)
    assert fs64 == 6 * os64

    # Upper-row 32-bit inner-product check against j >= floor(i/32)
    tiled_twice = 0
    for i in range(n64):
        for j_blk in range(i // 32, n64 // 32):
            for k in range(i + 1, n64):
                if adj[i][k]:
                    lo = max(32 * j_blk, i + 1)
                    hi = min(32 * (j_blk + 1), k)
                    for m in range(lo, hi):
                        tiled_twice += adj[i][m] * adj[m][k]
    assert tiled_twice == os64
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
