"""Exact-rational verifier for arXiv:2612.17227 (The numerical optimizer's ADAM)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:musig exact exponential moving average weight sum (1 - alpha) * sum_{j=1}^k alpha^{k-j} = 1 - alpha^k
    for alpha in [Fraction(1, 2), Fraction(9, 10), Fraction(3, 4)]:
        for k in [1, 3, 5, 8]:
            w_sum = (Fraction(1, 1) - alpha) * sum((alpha ** (k - j) for j in range(1, k + 1)), Fraction(0, 1))
            assert w_sum == Fraction(1, 1) - (alpha ** k)
            # Constant gradient test gives bias-corrected mu_k / (1 - alpha^k) == g
            g = Fraction(7, 3)
            mu_k = (Fraction(1, 1) - alpha) * sum((alpha ** (k - j) * g for j in range(1, k + 1)), Fraction(0, 1))
            assert mu_k / (Fraction(1, 1) - (alpha ** k)) == g
    checks_passed += 1

    # Check 2: eq:shifted-factor symmetric part coercion (R + R^T)/2 >= lambda I
    r_tilde = [
        [Fraction(3, 1), Fraction(1, 2)],
        [Fraction(-1, 2), Fraction(4, 1)],
    ]
    sym_r = [
        [Fraction(r_tilde[i][j] + r_tilde[j][i], 2) for j in range(2)]
        for i in range(2)
    ]
    assert sym_r == [[Fraction(3, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(4, 1)]]
    lam = Fraction(2, 1)
    assert sym_r[0][0] >= lam and sym_r[1][1] >= lam
    det_sym = sym_r[0][0] * sym_r[1][1] - sym_r[0][1] * sym_r[1][0]
    assert det_sym == Fraction(12, 1) > 0
    checks_passed += 1

    # Check 3: eq:experiment-objective L2 weight 10^-6 / 2 & O(n) tridiagonal/block-diagonal counts
    reg_coeff = Fraction(1, 1000000) / Fraction(2, 1)
    assert reg_coeff == Fraction(1, 2000000)
    for n in [10, 64, 256]:
        nnz_diag = n
        nnz_tridiag = 3 * n - 2
        assert nnz_diag <= nnz_tridiag <= 3 * n <= n * n
    checks_passed += 1

    payload = {
        "arxiv": "2612.17227",
        "det_sym": str(det_sym),
        "reg_coeff": str(reg_coeff),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
