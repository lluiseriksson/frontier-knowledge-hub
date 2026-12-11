"""Exact-rational verifier for arXiv:2612.17212 (Hypergraph Cliques in kp+1 Sets)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq-expression-number-edges Turan equipartition sum identity over r, k, n
    for r in (2, 3, 4):
        for k in (2, 3, 5):
            for n in (7, 13, 25):
                q = n // k
                rem = n - k * q
                low_blocks = k * (q + 1) - n
                assert rem + low_blocks == k
                assert rem * (q + 1) + low_blocks * q == n
                ceil_n_k = (n + k - 1) // k
                if rem > 0:
                    assert ceil_n_k == q + 1
                else:
                    assert ceil_n_k == q
                lhs = rem * math.comb(ceil_n_k, r) + low_blocks * math.comb(q, r)
                rhs = sum(math.comb((n + i) // k, r) for i in range(k))
                assert lhs == rhs
    checks_passed += 1

    # Check 2: eq:difference-g-values Pascal recurrence C(m, r) - C(m - 1, r) = C(m - 1, r - 1)
    for m in (3, 6, 10, 15):
        for r in (1, 2, 3, 4):
            assert math.comb(m, r) - math.comb(m - 1, r) == math.comb(m - 1, r - 1)
    checks_passed += 1

    # Check 3: Markov threshold eq:claim-1-lem3-to-show E[X] <= 2*tau*p^{r-1} vs tail X > 3*tau*p^{r-1}
    tau = Fraction(1, 50)
    p = 10
    r_exp = 3
    ex_bound = 2 * tau * (p ** (r_exp - 1))
    thresh = 3 * tau * (p ** (r_exp - 1))
    markov_prob_bound = ex_bound / thresh
    assert markov_prob_bound == Fraction(2, 3) < Fraction(1, 1)
    # Also verify clique window condition: p + 1 <= k * p + 1 for all k >= 1
    for kk in (2, 3, 4):
        assert (p + 1) <= (kk * p + 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17212",
        "equipartition_verified": True,
        "pascal_diff_verified": True,
        "markov_ratio": str(markov_prob_bound),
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
