"""Zero-float exact rational verification for arXiv:2612.11701 (Parallel Instance Decoding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Decoding depth eq:depth: D_direct = N * s_box vs D_PID = max_c(n_c + 1) + 1_{N>0}
    configs = [
        ([2, 3, 1], 4),
        ([5, 5], 4),
        ([1, 4, 2, 3], 4),
        ([6, 2, 2], 5),
    ]
    for counts, s_box in configs:
        N = sum(counts)
        d_direct = N * s_box
        d_pid = max(c + 1 for c in counts) + (1 if N > 0 else 0)
        assert d_pid <= d_direct
        assert d_direct - d_pid >= 0
        checks += 1

    # 2. F1 AM-HM inequality across positive rational P, R in (0, 1]
    for p_n in range(1, 6):
        for r_n in range(1, 6):
            p = Fraction(p_n, 5)
            r = Fraction(r_n, 5)
            f1 = 2 * p * r / (p + r)
            am = (p + r) / 2
            assert 0 < f1 <= am
            assert am - f1 == (p - r) ** 2 / (2 * (p + r))
            checks += 1

    # 3. Grounding Acc@tau & Markov inequality tau * Acc@tau <= mIoU
    ious = [Fraction(1, 10), Fraction(3, 10), Fraction(1, 2), Fraction(7, 10), Fraction(9, 10), Fraction(1)]
    miou = sum(ious) / len(ious)
    prev_acc = Fraction(2)
    for tau in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        acc = Fraction(sum(1 for u in ious if u >= tau), len(ious))
        assert acc <= prev_acc
        assert tau * acc <= miou
        prev_acc = acc
        checks += 2

    # 4. Throughput identities TPI * BPS = mean(B_i), TPI * CBPS = mean(C_i)
    times = [Fraction(3, 10), Fraction(1, 2), Fraction(2, 5)]
    boxes = [4, 7, 5]
    chars = [48, 84, 60]
    M = len(times)
    tpi = sum(times) / M
    bps = sum(boxes) / sum(times)
    cbps = sum(chars) / sum(times)
    assert tpi * bps == Fraction(sum(boxes), M)
    assert tpi * cbps == Fraction(sum(chars), M)
    checks += 2

    certs.append({"miou": str(miou), "bps": str(bps), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
