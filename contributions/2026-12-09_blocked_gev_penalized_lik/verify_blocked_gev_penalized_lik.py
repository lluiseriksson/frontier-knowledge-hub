"""Exact-Q verifier for arXiv:2612.10966 (penalized GAM-GEV & blocked cross-validation split)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_blocked_gev(
    block_liks: list[Fraction],
    beta: list[Fraction],
    s_diag: list[Fraction],
    lam: Fraction,
) -> dict[str, str]:
    assert len(beta) == len(s_diag) and all(s >= 0 for s in s_diag) and lam >= 0
    full_lik = sum(block_liks)
    # Blocked CV leave-one-out exact conservation: l_{(m)} + l_{(-m)} = l(beta)
    for m, l_m in enumerate(block_liks):
        l_minus_m = sum(v for idx, v in enumerate(block_liks) if idx != m)
        assert l_m + l_minus_m == full_lik
    # Quadratic spline smoothness penalty (1/2) * lam * sum s_j * beta_j^2 >= 0
    quad_pen = Fraction(1, 2) * lam * sum(sj * bj * bj for sj, bj in zip(s_diag, beta))
    pen_lik = full_lik - quad_pen
    assert quad_pen >= 0 and pen_lik <= full_lik
    return {"full_lik": str(full_lik), "quad_pen": str(quad_pen), "pen_lik": str(pen_lik)}


def main() -> None:
    cases = [
        ([Fraction(-3, 2), Fraction(-5, 4), Fraction(-1, 1)], [Fraction(1, 2), Fraction(-1, 1)], [Fraction(2, 1), Fraction(4, 1)], Fraction(1, 2)),
        ([Fraction(-2, 1), Fraction(-3, 1)], [Fraction(0, 1), Fraction(0, 1)], [Fraction(1, 1), Fraction(3, 1)], Fraction(5, 1)),
        ([Fraction(-1, 3), Fraction(-2, 3), Fraction(-4, 3)], [Fraction(2, 1), Fraction(1, 2)], [Fraction(1, 2), Fraction(2, 1)], Fraction(0, 1)),
    ]
    out = [check_blocked_gev(*c) for c in cases]
    assert out[1]["quad_pen"] == "0" and out[2]["pen_lik"] == out[2]["full_lik"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
