"""Zero-float exact-Q verifier for arXiv:2612.11320 (Active Transient Fisher & BALD)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def diag_fisher_trace(fu: list[Fraction], fl: list[Fraction], fs: list[Fraction]) -> Fraction:
    assert all(u >= 0 and l >= 0 and s >= 0 for u, l, s in zip(fu, fl, fs))
    return sum(u / (Fraction(1) + l + s) for u, l, s in zip(fu, fl, fs))


def tsallis_bald(preds: list[list[Fraction]]) -> Fraction:
    s = len(preds)
    c = len(preds[0])
    pbar = [sum(preds[i][j] for i in range(s)) / s for j in range(c)]
    imp = lambda p: Fraction(1) - sum(x * x for x in p)
    gap = imp(pbar) - sum(imp(p) for p in preds) / s
    var = sum(sum((preds[i][j] - pbar[j]) ** 2 for j in range(c)) for i in range(s)) / s
    assert gap == var and gap >= Fraction(0)
    return gap


def main() -> None:
    cases = [
        (
            [Fraction(2), Fraction(3, 2)], [Fraction(1), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)],
            [[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(3, 4)]],
        ),
        (
            [Fraction(1, 2), Fraction(1, 2)], [Fraction(2), Fraction(2)], [Fraction(1), Fraction(1)],
            [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]],
        ),
    ]
    digests = []
    for fu, fl, fs, preds in cases:
        tr = diag_fisher_trace(fu, fl, fs)
        tr_no_s = diag_fisher_trace(fu, fl, [Fraction(0)] * len(fs))
        assert Fraction(0) <= tr <= tr_no_s
        g = tsallis_bald(preds)
        digests.append({"tr": f"{tr.numerator}/{tr.denominator}", "bald_q": f"{g.numerator}/{g.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
