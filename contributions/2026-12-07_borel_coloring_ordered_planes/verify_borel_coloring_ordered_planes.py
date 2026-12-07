#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06963 (Borel coloring via ordered planes)."""

import hashlib
import itertools
import json


def lcs_len(u: list[tuple[int, int, int]], v: list[tuple[int, int, int]]) -> int:
    n, m = len(u), len(v)
    dp = [0] * (m + 1)
    for x in u:
        prev = 0
        for j, y in enumerate(v):
            temp = dp[j + 1]
            if x == y:
                dp[j + 1] = prev + 1
            else:
                if dp[j] > dp[j + 1]:
                    dp[j + 1] = dp[j]
            prev = temp
    return dp[m]


def lcs_int(u: list[int], v: list[int]) -> int:
    m = len(v)
    dp = [0] * (m + 1)
    for x in u:
        prev = 0
        for j, y in enumerate(v):
            temp = dp[j + 1]
            if x == y:
                dp[j + 1] = prev + 1
            else:
                if dp[j] > dp[j + 1]:
                    dp[j + 1] = dp[j]
            prev = temp
    return dp[m]


def verify_planes(p: int) -> tuple[int, int]:
    """Check Lemma lem:planes: all distinct plane words V_{t,a} have LCS <= 2."""
    words: list[list[tuple[int, int, int]]] = []
    for t in range(p):
        for a in range(p):
            pts = []
            for x in range(p):
                for y in range(p):
                    z = (a - (t * t * x + t * y)) % p
                    key = (2 * t * x + y) % p
                    pts.append((key, x, (x, y, z)))
            pts.sort(key=lambda item: (item[0], item[1]))
            word = [item[2] for item in pts]
            assert len(word) == p * p
            words.append(word)
    max_lcs = 0
    for u, v in itertools.combinations(words, 2):
        val = lcs_len(u, v)
        if val > max_lcs:
            max_lcs = val
        assert val <= 2
    return len(words), max_lcs


def main() -> None:
    # 1. Lemma lem:planes exhaustive verification for p = 3 (9 planes) and p = 5 (25 planes)
    n3, max3 = verify_planes(3)
    n5, max5 = verify_planes(5)
    assert n3 == 9 and max3 <= 2
    assert n5 == 25 and max5 <= 2

    # 2. Lemma lem:runs check for Bukh-Ma periodic run words on B = 3, H = 12, M = 36 (T_1 vs T_2):
    B = 3
    H = 4 * B  # 12
    M = B * H  # 36
    T1 = ([1, 2, 3] * (M // B))[:M]
    T2 = ([1] * H + [2] * H + [3] * H)[:M]
    assert len(T1) == M and len(T2) == M
    lcs_runs = lcs_int(T1, T2)
    bound_runs = M // B + (2 * M) // H
    assert lcs_runs <= bound_runs  # 12 + 6 = 18

    witness = {
        "arxiv_id": "2612.06963",
        "planes_p3": [n3, max3],
        "planes_p5": [n5, max5],
        "bukh_ma_lcs_runs": lcs_runs,
        "bukh_ma_bound": bound_runs,
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
