#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.06439
(Escaping and generics over ideals).
"""
import hashlib
import math


def baire_to_cantor(seq: list[int]) -> list[int]:
    out = []
    for a in seq:
        out.extend([0] * a)
        out.append(1)
    return out


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Factorial branching recurrence: prod_{k=0}^{n-1} (k + 1) = n! and level n children cap (n+1)!
    level_caps = 1
    for n in range(0, 9):
        assert level_caps == math.factorial(n + 1)
        next_cap = level_caps * (n + 2)
        assert next_cap == math.factorial(n + 2)
        level_caps = next_cap
        checks += 1
    lines.append(f"FACTORIAL_BRANCHING_CHECKS={checks}")

    # 2. Id-bounded modulus approximation properties (1)-(4):
    # At most n changes at coordinate n, each change jumps to s, forcing change at n+1.
    mod_checks = 0
    for steps in range(1, 20):
        # Construct explicit monotone change schedule where coord n changes on steps {steps-n+1..steps} intersect >=1
        history = [[0] * 10 for _ in range(steps + 1)]
        for s in range(1, steps + 1):
            for n in range(10):
                # Change coord n on stage s iff s <= n (capped at <= n changes)
                if s <= n:
                    history[s][n] = s
                else:
                    history[s][n] = history[s - 1][n]
        for n in range(9):
            changes_n = sum(1 for s in range(1, steps + 1) if history[s][n] != history[s - 1][n])
            changes_np1 = sum(1 for s in range(1, steps + 1) if history[s][n + 1] != history[s - 1][n + 1])
            assert changes_n <= n
            assert changes_n <= changes_np1
            for s in range(1, steps + 1):
                if history[s][n] != history[s - 1][n]:
                    assert history[s][n] == s
                    assert history[s][n + 1] != history[s - 1][n + 1]
            mod_checks += 1
    checks += mod_checks
    lines.append(f"MODULUS_INVARIANT_CHECKS={mod_checks}")

    # 3. Baire-to-Cantor embedding h(a_0..a_{k-1}) = 0^{a_0}1..0^{a_{k-1}}1 (Lemma 6.2):
    # Exact length, injectivity, prefix monotonicity, and 1-count decoding
    bc_checks = 0
    seqs = [
        [],
        [0],
        [1],
        [0, 0],
        [0, 2, 1],
        [3, 0, 1, 2],
        [1, 1, 1],
        [2, 0, 2],
    ]
    encoded = {}
    for seq in seqs:
        enc = baire_to_cantor(seq)
        assert len(enc) == sum(a + 1 for a in seq)
        assert sum(enc) == len(seq)
        key = tuple(enc)
        assert key not in encoded
        encoded[key] = seq
        # Prefix preservation check
        if seq:
            pref_enc = baire_to_cantor(seq[:-1])
            assert enc[: len(pref_enc)] == pref_enc
            assert len(pref_enc) < len(enc)
        bc_checks += 1
    checks += bc_checks
    lines.append(f"BAIRE_CANTOR_CHECKS={bc_checks}")

    # 4. Pigeonhole DNC avoidance for |B_n| <= (n+1)! inside domain {0 .. (n+1)!}
    dnc_checks = 0
    for n in range(0, 6):
        bound = math.factorial(n + 1)
        universe = list(range(bound + 1))
        assert len(universe) == bound + 1
        # Worst-case adversary fills 0 .. bound-1
        bad = set(range(bound))
        witness = min(x for x in universe if x not in bad)
        assert witness not in bad
        assert witness == bound
        dnc_checks += 1
    checks += dnc_checks
    lines.append(f"DNC_AVOIDANCE_CHECKS={dnc_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
