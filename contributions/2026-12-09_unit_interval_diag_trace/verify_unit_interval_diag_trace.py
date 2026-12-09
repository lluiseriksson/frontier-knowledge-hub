"""Exact-Q verifier for arXiv:2612.10947 (unit-interval square diagonal trace & separating code)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_unit_interval(a: Fraction, b: Fraction, u_pq: Fraction, u_qp: Fraction, x_a: Fraction, x_b: Fraction) -> dict[str, str]:
    assert a <= b <= a + 1
    # S(I) = [a, a+1] x [b-1, b] intersected with diagonal {(t, t)} = [max(a, b-1), min(a+1, b)] = [a, b]
    lo = max(a, b - 1)
    hi = min(a + 1, b)
    assert lo == a and hi == b and hi - lo == b - a >= 0
    # Separating fractional cover invariant: x_a + x_b >= u_pq, u_pq + u_qp >= 1 => max >= 1/2
    assert u_pq + u_qp >= 1 and x_a + x_b >= u_pq
    assert max(u_pq, u_qp) >= Fraction(1, 2)
    return {"lo": str(lo), "hi": str(hi), "len": str(hi - lo)}


def main() -> None:
    cases = [
        (Fraction(1, 3), Fraction(4, 3), Fraction(1, 2), Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)),
        (Fraction(-2, 5), Fraction(1, 5), Fraction(3, 4), Fraction(1, 4), Fraction(2, 5), Fraction(3, 5)),
        (Fraction(5, 2), Fraction(5, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 3), Fraction(0, 1)),
    ]
    out = [check_unit_interval(*c) for c in cases]
    assert out[0]["len"] == "1" and out[2]["len"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
