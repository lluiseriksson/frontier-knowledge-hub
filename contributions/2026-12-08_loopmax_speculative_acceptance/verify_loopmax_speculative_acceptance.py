"""Zero-float exact rational verification for arXiv:2612.11533 (LoopMax Speculative Decoding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    pairs = [
        ([Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),
        ([Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)], [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)]),
        ([Fraction(1, 10), Fraction(4, 5), Fraction(1, 10)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]),
    ]
    for s, q in pairs:
        assert sum(s) == 1 and sum(q) == 1
        alpha = [min(Fraction(1), s[i] / q[i]) for i in range(len(s))]
        accept_prob = sum(q[i] * alpha[i] for i in range(len(s)))
        tv = Fraction(1, 2) * sum(abs(s[i] - q[i]) for i in range(len(s)))
        assert accept_prob == 1 - tv and 0 < accept_prob <= 1
        # Exact target recovery
        res_unnorm = [max(s[i] - q[i], Fraction(0)) for i in range(len(s))]
        assert sum(res_unnorm) == 1 - accept_prob == tv
        if tv > 0:
            recovered = [q[i] * alpha[i] + res_unnorm[i] for i in range(len(s))]
            assert recovered == s
        checks += 3

    # Exact s == q => accept_prob == 1, TV == 0
    s0 = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(q_i * min(Fraction(1), s_i / q_i) for s_i, q_i in zip(s0, s0)) == 1
    checks += 1

    certs.append({"last_accept": str(accept_prob), "last_tv": str(tv), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
