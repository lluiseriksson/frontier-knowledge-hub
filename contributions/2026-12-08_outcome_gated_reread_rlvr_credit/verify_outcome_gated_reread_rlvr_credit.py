"""Zero-float exact rational verification for arXiv:2612.11646 (Outcome-Gated RLVR)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    rollouts = [
        ([Fraction(4, 5), Fraction(3, 5), Fraction(1, 5), Fraction(2, 5)], [1, 1, 0, 0]),
        ([Fraction(9, 10), Fraction(1, 10), Fraction(3, 10)], [1, 0, 0]),
        ([Fraction(1, 2)] * 5, [1, 1, 0, 0, 0]),
    ]
    for probs, err in rollouts:
        T = len(probs)
        pbar = sum(probs) / T
        w = [Fraction(1) + p - pbar for p in probs]
        assert sum(w) == Fraction(T)
        assert all(Fraction(0) <= wi <= Fraction(2) for wi in w)
        if len(set(probs)) == 1:
            assert all(wi == Fraction(1) for wi in w)
        E_idx = [i for i, ei in enumerate(err) if ei == 1]
        S_idx = [i for i, ei in enumerate(err) if ei == 0]
        mu_E = sum(probs[i] for i in E_idx) / len(E_idx)
        mu_S = sum(probs[i] for i in S_idx) / len(S_idx)
        alpha = Fraction(len(E_idx), T)
        lhs = sum((w[t] - Fraction(1)) * err[t] for t in range(T)) / T
        rhs = alpha * (Fraction(1) - alpha) * (mu_E - mu_S)
        assert lhs == rhs
        checks += 1
        certs.append({"T": str(T), "alpha": str(alpha), "gap": str(lhs)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
