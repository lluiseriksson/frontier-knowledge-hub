#!/usr/bin/env python3
"""Exact integer/rational/Boolean verification for arXiv:2611.34740 (Unitary Synthesis with a Unary Tracker)."""

from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction


def check_unary_lookup_and_gate_identities() -> int:
    checks = 0
    # Lemma 2.2: Hamming weight 1 register e_x implements Boolean function f(x) via CNOTs, reversibly
    for n in (2, 3):
        N = 1 << n
        for mask in range(1 << N):
            for x in range(N):
                fx = (mask >> x) & 1
                e_x = [1 if idx == x else 0 for idx in range(N)]
                for y in (0, 1):
                    # Accumulate XOR from wires i where f(i) == 1
                    res = y
                    for i in range(N):
                        if (mask >> i) & 1:
                            res ^= e_x[i]
                    assert res == (y ^ fx)
                    # Reverse same CNOTs recovers y
                    res2 = res
                    for i in range(N):
                        if (mask >> i) & 1:
                            res2 ^= e_x[i]
                    assert res2 == y
                    checks += 1

    # Sec 4.1: Direct unary wire CNOT-cV-CNOT branch action on {00, 10, 01, 11}:
    # |00> -> c=0 (identity on both); |10> -> |10>; |01> -> |11>; |11> -> |01> (control=0 => untouched!)
    for q0, q1 in itertools.product((0, 1), repeat=2):
        # CNOT from q1 to q0: (q0 ^ q1, q1)
        c = q0 ^ q1
        # Control c enables gate on target q1 iff (q0, q1) in {(1,0), (0,1)}
        assert (c == 1) == (q0 + q1 == 1)
        # Reversing CNOT on (c, q1_new) restores Hamming weight 1 when originally 1:
        for q1_new in (0, 1):
            if q0 + q1 == 1:
                assert c == 1
                out0, out1 = c ^ q1_new, q1_new
                assert out0 + out1 == 1
            else:
                assert c == 0
                out0, out1 = c ^ q1, q1
                assert (out0, out1) == (q0, q1)
            checks += 1

    # Fredkin fold / uncompute exact truth table on (t, a0, a1) with Hamming weight (a0,a1) <= 1
    for t in (0, 1):
        for a0, a1 in ((0, 0), (1, 0), (0, 1)):
            # CSWAP(t; a0, a1)
            na0, na1 = (a1, a0) if t == 1 else (a0, a1)
            if (a0, a1) == (0, 0):
                assert (na0, na1) == (0, 0)
            elif (t, a0, a1) in ((0, 1, 0), (1, 0, 1)):
                # Folded state always lands on na0 = 1, na1 = 0!
                assert (na0, na1) == (1, 0)
            checks += 1
    return checks


def check_qsd_volume_and_scaling() -> int:
    checks = 0
    # Sec 4.2-4.3: 4^{n-k} = (N/B)^2 and geometric rotation sum sum_{j=k+1}^n 4^{n-j} * 2^j < 2 * N^2 / B
    for n in range(2, 11):
        N = 1 << n
        for k in range(1, n):
            B = 1 << k
            blocks = 4 ** (n - k)
            assert blocks == (N // B) ** 2
            rot_sum = sum((4 ** (n - j)) * (1 << j) for j in range(k + 1, n + 1))
            # Exact closed form: sum_{j=k+1}^n 2^{2n - j} = 2^{2n - k} - 2^n = N^2 / B - N!
            exact_closed = (N * N) // B - N
            assert rot_sum == exact_closed
            assert rot_sum < (N * N) // B
            checks += 1

            # Volume V = (n + a) * (N^2 / a) <= 2 * N^2 whenever n <= a <= N and B <= a < 2*B
            for a in (max(n, B), min(N, 2 * B - 1)):
                if a < B or a >= 2 * B or a < n or a > N:
                    continue
                vol_exact = Fraction((n + a) * N * N, a)
                assert vol_exact == Fraction(n * N * N, a) + N * N
                assert vol_exact <= 2 * N * N
                assert Fraction(N * N, B) < Fraction(2 * N * N, a) or a == B
                checks += 1

    # CSD branch count & precision-sharing advantage:
    for n in range(1, 10):
        N = 1 << n
        M = N - 1
        # Total branches across M CSD factors is (N - 1) * (N / 2)
        total_branches = M * (N // 2)
        assert 2 * total_branches == N * (N - 1)
        checks += 1
    return checks


def main() -> None:
    c_un = check_unary_lookup_and_gate_identities()
    c_qs = check_qsd_volume_and_scaling()
    total = c_un + c_qs
    payload = json.dumps({"unary_gates": c_un, "qsd_volume": c_qs, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"UNARY_GATE_CHECKS={c_un}")
    print(f"QSD_VOLUME_CHECKS={c_qs}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
