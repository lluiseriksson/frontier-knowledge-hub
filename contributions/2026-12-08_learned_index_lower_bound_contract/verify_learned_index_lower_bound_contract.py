"""Zero-float exact verification for arXiv:2612.11649 (Dataset Index CorrectLB)."""
from __future__ import annotations

import bisect
import hashlib
import json


def check_correct_lb(A: list[int], k: int, p: int) -> bool:
    if not (0 <= p <= len(A)):
        return False
    if p > 0 and not (A[p - 1] < k):
        return False
    if p < len(A) and not (k <= A[p]):
        return False
    return all(A[i] < k for i in range(p)) and all(k <= A[i] for i in range(p, len(A)))


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    arrays = [
        [],
        [5],
        [1, 3, 3, 3, 7, 10],
        [-10, -5, 0, 0, 4, 9, 12],
    ]
    keys = [-100, -5, 0, 1, 3, 5, 8, 12, 100]
    for A in arrays:
        assert all(A[i] <= A[j] for i in range(len(A)) for j in range(i + 1, len(A)))
        for k in keys:
            p = bisect.bisect_left(A, k)
            assert check_correct_lb(A, k, p)
            checks += 1
        certs.append({"len": str(len(A)), "lb3": str(bisect.bisect_left(A, 3))})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
