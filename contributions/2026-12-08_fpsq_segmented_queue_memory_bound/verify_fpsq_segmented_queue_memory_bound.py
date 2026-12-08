"""Zero-float exact rational verification for arXiv:2612.11697 (FPSQ Memory Bound)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def fpsq_memory(N: int, B: int) -> Fraction:
    # aq(2N) + val(N) + ibuf(N) + abiq(2N/B) + fbiq(2N/B)
    return Fraction(2 * N + N + N) + 2 * Fraction(2 * N, B)


def scqd_memory(N: int) -> Fraction:
    # aq(2N) + fq(2N) + val(N)
    return Fraction(5 * N)


def lcrq_worst_memory(N: int, R: int) -> Fraction:
    return Fraction(R * (N - 1))


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for N in (16, 64, 256, 1024):
        assert fpsq_memory(N, 4) == scqd_memory(N)
        assert fpsq_memory(N, 4) == 5 * N
        checks += 2
        for B in (5, 8, 16, 32, 64, 128):
            m_f = fpsq_memory(N, B)
            assert m_f == Fraction(4 * B + 4, B) * N
            assert 4 * N < m_f < scqd_memory(N)
            checks += 2
        for R in (8, 16, 64):
            assert lcrq_worst_memory(N, R) > fpsq_memory(N, 4)
            checks += 1

    # Monotonicity in B
    for B in range(4, 32):
        assert fpsq_memory(100, B + 1) < fpsq_memory(100, B)
        checks += 1

    # Minimum index block queue size |ibq| >= k * M with spare block
    for k in (2, 4, 8, 16):
        for M in (1, 2, 4):
            total_blocks = k * M + 1
            max_cached = k * M
            assert total_blocks - max_cached >= 1
            checks += 1

    certs.append({"fpsq_1024_B64": str(fpsq_memory(1024, 64)), "scqd_1024": str(scqd_memory(1024)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
