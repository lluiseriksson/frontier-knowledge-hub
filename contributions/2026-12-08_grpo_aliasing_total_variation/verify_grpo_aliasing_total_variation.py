"""Zero-float exact-Q verifier for arXiv:2612.11363 (GRPO Coordination Aliasing)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tv_dist(p: list[Fraction], q: list[Fraction]) -> Fraction:
    return Fraction(1, 2) * sum(abs(a - b) for a, b in zip(p, q))


def mix_dist(rho: Fraction, q: list[Fraction], pret: list[Fraction]) -> list[Fraction]:
    return [(Fraction(1) - rho) * qi + rho * pi for qi, pi in zip(q, pret)]


def main() -> None:
    cases = [
        (
            Fraction(1, 4),
            [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)],
            [Fraction(1, 1), Fraction(0), Fraction(0)],
            [Fraction(0), Fraction(1, 2), Fraction(1, 2)],
        ),
        (
            Fraction(2, 5),
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            [Fraction(3, 4), Fraction(1, 4), Fraction(0)],
            [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)],
        ),
        (
            Fraction(0, 1),
            [Fraction(2, 5), Fraction(3, 5)],
            [Fraction(1, 1), Fraction(0)],
            [Fraction(0), Fraction(1, 1)],
        ),
    ]
    digests = []
    for rho, q, pa_ret, pb_ret in cases:
        pa = mix_dist(rho, q, pa_ret)
        pb = mix_dist(rho, q, pb_ret)
        assert sum(pa) == Fraction(1) and sum(pb) == Fraction(1)
        tv_ret = tv_dist(pa_ret, pb_ret)
        tv_obs = tv_dist(pa, pb)
        assert tv_obs == rho * tv_ret
        assert tv_obs <= rho
        digests.append({"tv_obs": f"{tv_obs.numerator}/{tv_obs.denominator}", "tv_ret": f"{tv_ret.numerator}/{tv_ret.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
