"""Zero-float exact rational verification for arXiv:2612.11711 (Action Decision Models)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Soft equivalent-action target normalization and baseline zero expectation
    for K in (2, 4, 8, 12):
        for M_t in range(1, K + 1):
            equiv_flags = [1 if i < M_t else 0 for i in range(K)]
            y = [Fraction(f, M_t) for f in equiv_flags]
            assert sum(y) == 1
            assert all(val >= 0 for val in y)
            # Zero-mean advantage baseline b_k = f_k - M_t / K
            b_eq = [Fraction(f) - Fraction(M_t, K) for f in equiv_flags]
            assert sum(b_eq) == 0
            # Mean over K uniform draws is identically zero
            assert sum(b_eq) / K == 0
            checks += 2

    # 2. Positive batch-normalized weight sum sum_t w_t == L
    v_sets = [
        [Fraction(1, 2), Fraction(3, 2), Fraction(1), Fraction(2)],
        [Fraction(3, 4), Fraction(5, 4), Fraction(2, 3), Fraction(4, 3), Fraction(1)],
    ]
    for v in v_sets:
        L = len(v)
        mean_v = sum(v) / L
        w = [val / mean_v for val in v]
        assert sum(w) == L
        assert sum(w) / L == 1
        assert all(val > 0 for val in w)
        checks += 2

    certs.append({"max_K": "12", "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
