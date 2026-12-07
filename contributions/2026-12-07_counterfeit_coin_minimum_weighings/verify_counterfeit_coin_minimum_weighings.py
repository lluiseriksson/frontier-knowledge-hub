"""Zero-float exact integer verifier for arXiv:2612.06862:
On the Nonexistence of Candidate Comparison Methods for Minimum Solutions of the Counterfeit Coin Problems
(Takehiro Tokuda, Yoshimichi Watanabe).
"""

import hashlib
import json


def min_weighings_unclassified(n: int) -> int:
    """Smallest k such that 2*n <= 3^k - 3."""
    k = 1
    while (3 ** k) - 3 < 2 * n:
        k += 1
    return k


def min_weighings_later(m: int) -> int:
    """Smallest t such that 2*m <= 3^t."""
    t = 1
    while (3 ** t) < 2 * m:
        t += 1
    return t


def solve_initial_unclassified(n: int) -> tuple[int, int, int, int]:
    """Find (k, x, y, z) satisfying Lemma lem3(1):
    3^{k-1} - 3 < 2n <= 3^k - 3, n = x+y+z, x=y>0, x+y <= 3^{k-1}, 2z <= 3^{k-1}.
    Note: for (x, y) classified with (x + y) <= 3^{k-1}, actual classified threshold is 2*x <= 3^{k-1},
    Wait: x+y candidates means x heavy + y light = 2*x <= 3^{k-1}!"""
    k = min_weighings_unclassified(n)
    cap = 3 ** (k - 1)
    assert cap - 3 < 2 * n <= (3 ** k) - 3
    for x in range(1, cap // 2 + 1):
        y = x
        z = n - x - y
        if z >= 0 and (x + y <= cap) and (2 * z <= cap):
            return k, x, y, z
    raise AssertionError(f"No initial weighing for n={n}")


def solve_later_unclassified(m: int, n: int) -> tuple[int, int, int, int, int, int]:
    """Find (t, x, y, z, alpha, beta) satisfying Lemma lem3(2) using genuine coin padding alpha+beta <= n-m."""
    t = min_weighings_later(m)
    cap = 3 ** (t - 1)
    assert cap < 2 * m <= (3 ** t)
    for z in range(cap // 2 + 1):
        rem = m - z
        if rem <= 0 or rem > cap:
            continue
        # Partition rem = x + y with x+alpha = y+beta <= rem + (n-m)? Split as balanced as possible:
        x = rem // 2
        y = rem - x
        # Balance sides by adding alpha, beta genuine coins (from n - m available genuine coins):
        if x == y:
            alpha = beta = 0
        elif y > x:
            alpha = y - x
            beta = 0
        else:
            alpha = 0
            beta = x - y
        if (alpha + beta <= n - m) and (x + alpha == y + beta) and (x + alpha > 0) and (x + y > 0):
            return t, x, y, z, alpha, beta
    raise AssertionError(f"No later weighing for m={m}, n={n}")


def main() -> int:
    passed = 0
    total = 0

    # 1. Verify Lemma lem1, lem2, lem3(1)-(2), and lem4 across ALL coin counts n in [3, 120]:
    sharp_thresholds = {}
    for n in range(3, 121):
        total += 1
        k, x, y, z = solve_initial_unclassified(n)
        assert x + y + z == n
        assert x == y > 0
        assert x + y <= (3 ** (k - 1))
        assert 2 * z <= (3 ** (k - 1))
        if z > 0:
            t, lx, ly, lz, alpha, beta = solve_later_unclassified(z, n)
            assert lx + ly + lz == z
            assert lx + alpha == ly + beta > 0
            assert alpha + beta <= n - z
            assert t <= k - 1
        passed += 1
        if n in (3, 4, 12, 13, 39, 40, 120):
            sharp_thresholds[n] = {"k": k, "x": x, "z": z}

    # 2. Verify sharp classic boundary n = (3^k - 3)/2 for k = 2, 3, 4, 5:
    for k in (2, 3, 4, 5):
        n_max = ((3 ** k) - 3) // 2
        total += 2
        assert min_weighings_unclassified(n_max) == k
        assert min_weighings_unclassified(n_max + 1) == k + 1
        # At maximum n_max = (3^k - 3)/2, balanced split puts x = y = (3^{k-1} - 1)/2, z = (3^{k-1} - 1)/2!
        kk, x, y, z = solve_initial_unclassified(n_max)
        assert kk == k and x + y == (3 ** (k - 1)) - 1 and 2 * z == (3 ** (k - 1)) - 1
        passed += 2

    cert_payload = {
        "arxiv_id": "2612.06862",
        "sharp_thresholds": sharp_thresholds,
        "passed_checks": passed,
        "total_checks": total,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
