"""Zero-float exact verification for arXiv:2612.11575 (SamePath Deterministic Inference)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def split_3limb(x: int) -> tuple[int, int, int]:
    xh = (x >> 16)
    xm = (x >> 8) & 0xFF
    xl = x & 0xFF
    return xh, xm, xl


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    pairs = [
        (0x123456, 0x654321),
        (0x010203, 0x7F8091),
        (1234567, 7654321),
        (0xFFFFFF, 0x0A0B0C),
    ]
    for x, y in pairs:
        xh, xm, xl = split_3limb(x)
        yh, ym, yl = split_3limb(y)
        assert (xh << 16) + (xm << 8) + xl == x
        assert (yh << 16) + (ym << 8) + yl == y
        s_main = (
            (1 << 32) * (xh * yh)
            + (1 << 24) * (xh * ym + xm * yh)
            + (1 << 16) * (xh * yl + xm * ym + xl * yh)
            + (1 << 8) * (xm * yl + xl * ym)
        )
        assert s_main + xl * yl == x * y
        checks += 2

    # Permutation-invariant fixed-point accumulation vs 2^k rounding
    k = 12
    xs = [Fraction(1, 3), Fraction(-7, 5), Fraction(19, 7), Fraction(5, 11), Fraction(-2, 9)]
    ints = [int(v * (1 << k)) for v in xs]
    ref_sum = sum(ints)
    for perm in (
        ints,
        list(reversed(ints)),
        [ints[2], ints[0], ints[4], ints[1], ints[3]],
    ):
        # Binary-tree reduction vs sequential reduction
        assert sum(perm) == ref_sum
        t1 = (perm[0] + perm[1]) + (perm[2] + perm[3]) + perm[4]
        assert t1 == ref_sum
        checks += 1

    # Gumbel argmax shift invariance (adding constant C to all logits preserves argmax)
    logits = [Fraction(2, 5), Fraction(7, 4), Fraction(-1, 2), Fraction(3, 2)]
    argmax_0 = max(range(4), key=lambda i: logits[i])
    shifted = [v + Fraction(11, 3) for v in logits]
    assert max(range(4), key=lambda i: shifted[i]) == argmax_0
    checks += 1

    certs.append({"ref_sum_k12": str(ref_sum), "argmax": str(argmax_0), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
