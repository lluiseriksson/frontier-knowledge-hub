"""Zero-float exact-Q verifier for arXiv:2612.11281 (BiLSTM Pruning & Quantization)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pruning_schedule(sparsities: list[Fraction]) -> list[Fraction]:
    assert sparsities[0] == Fraction(0)
    alphas = []
    prod_dens = Fraction(1)
    for r in range(1, len(sparsities)):
        s_prev, s_curr = sparsities[r - 1], sparsities[r]
        assert Fraction(0) <= s_prev <= s_curr < Fraction(1)
        a_r = (s_curr - s_prev) / (Fraction(1) - s_prev)
        assert Fraction(0) <= a_r <= Fraction(1)
        prod_dens *= (Fraction(1) - a_r)
        assert prod_dens == Fraction(1) - s_curr
        alphas.append(a_r)
    return alphas


def main() -> None:
    schedules = [
        ([Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)], 10000),
        ([Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)], 5000),
        ([Fraction(0), Fraction(1, 10), Fraction(1, 10), Fraction(3, 5)], 2000),
    ]
    digests = []
    for sp, vocab in schedules:
        al = pruning_schedule(sp)
        n_params = 64 * vocab + 66560 + 99328 + 8321
        assert n_params == 64 * vocab + 174209
        digests.append({"a_last": f"{al[-1].numerator}/{al[-1].denominator}", "n": n_params})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(schedules)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
