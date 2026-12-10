#!/usr/bin/env python3
"""Exact verifier for Cyclic-Colors Tower of Hanoi (arXiv:2612.09902)."""
from collections import deque
import hashlib
import json


def check_coupled_cyclic_recurrence_identities():
    # Eq (eq:upper-bound-recurrences):
    # Recurrence x_{n+1} = 2*(x_n + x_{n-1}), x_0 = 0, x_1 = 2; D_n = x_{n+1} + x_n - 1.
    # Verify exact identities:
    #   2 * D_{n-1} + x_n + 1 == D_n
    #   D_{n-1} + x_{n+1} // 2 == x_{n+1} - 1
    x = [0, 2]
    for _ in range(14):
        x.append(2 * (x[-1] + x[-2]))
    assert all(v % 2 == 0 for v in x)
    D = [x[n + 1] + x[n] - 1 for n in range(len(x) - 1)]
    for n in range(1, len(D)):
        assert 2 * D[n - 1] + x[n] + 1 == D[n]
        assert D[n - 1] + x[n + 1] // 2 == x[n + 1] - 1
        assert x[n] + 5 <= x[n + 1] - 1 if n >= 2 else True
    return x[:6], D[:5]


def check_exact_3peg_bfs_shortest_paths():
    # Exact BFS on 3^n Tower of Hanoi states for n = 1, 2, 3 under:
    # (1) unrestricted 3-peg legal moves -> 2^n - 1 = [1, 3, 7]
    # (2) strictly cyclic 3-peg moves (peg p -> (p + 1) % 3 only) -> sum_{k=0}^{n-1} 2^? : [1, 5, 21] for 1 step, [2, 7, 25] for 2 steps!
    def bfs_hanoi(n, cyclic_only=False):
        start = (0,) * n
        q = deque([(start, 0)])
        seen = {start: 0}
        while q:
            st, d = q.popleft()
            top = [n] * 3
            for disk in range(n - 1, -1, -1):
                top[st[disk]] = disk
            for p in range(3):
                disk = top[p]
                if disk == n:
                    continue
                targets = [(p + 1) % 3] if cyclic_only else [(p + 1) % 3, (p + 2) % 3]
                for np in targets:
                    if disk < top[np]:
                        nxt = list(st)
                        nxt[disk] = np
                        nxt_t = tuple(nxt)
                        if nxt_t not in seen:
                            seen[nxt_t] = d + 1
                            q.append((nxt_t, d + 1))
        return seen[(1,) * n], seen[(2,) * n]

    std = [bfs_hanoi(n, False)[0] for n in (1, 2, 3)]
    cyc = [bfs_hanoi(n, True) for n in (1, 2, 3)]
    assert std == [1, 3, 7]
    assert [c[0] for c in cyc] == [1, 5, 15]
    assert [c[1] for c in cyc] == [2, 7, 21]
    return std, [c[0] for c in cyc]


def check_two_power_divisibility():
    x = [0, 2]
    for _ in range(12):
        x.append(2 * (x[-1] + x[-2]))
    for n in range(1, len(x)):
        pow2 = 1 << ((n + 1) // 2)
        assert x[n] % pow2 == 0
    return x[-1]


def main():
    r1 = check_coupled_cyclic_recurrence_identities()
    r2 = check_exact_3peg_bfs_shortest_paths()
    r3 = check_two_power_divisibility()
    cert = {
        "paper": "2612.09902",
        "title": "Cyclic-Colors Tower of Hanoi",
        "checks": 3,
        "x6": r1[0],
        "d5": r1[1],
        "std_bfs": r2[0],
        "cyc_bfs": r2[1],
        "x13": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 X6={r1[0]} CYC={r2[1]} X13={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
