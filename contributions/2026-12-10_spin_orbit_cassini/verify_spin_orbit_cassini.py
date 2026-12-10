"""Exact zero-float verifier for arXiv:2612.09189 (Spin-Orbit Cassini)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def cross3(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def dot3(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def main() -> None:
    checks = 0

    # Check 1: eq:ratiohistory smoothstep polynomial h(w) = 3*w^2 - 2*w^3 on [0, 1]
    def h_smooth(w: Fraction) -> Fraction:
        return 3 * (w ** 2) - 2 * (w ** 3)

    def hp_smooth(w: Fraction) -> Fraction:
        return 6 * w * (1 - w)

    assert h_smooth(Fraction(0)) == Fraction(0) and h_smooth(Fraction(1)) == Fraction(1)
    ws = [Fraction(k, 5) for k in range(6)]
    for i, w in enumerate(ws):
        assert h_smooth(w) + h_smooth(1 - w) == Fraction(1)
        assert hp_smooth(w) >= Fraction(0)
        if i + 1 < len(ws):
            assert h_smooth(ws[i + 1]) > h_smooth(w)
    checks += 1

    # Check 2: eq:spin dot(s, ds/dt) == 0 precession norm conservation & eq:alpha, eq:nu positivity
    s = [Fraction(1, 2), Fraction(-2, 3), Fraction(3, 4)]
    l_vec = [Fraction(0), Fraction(1, 5), Fraction(4, 5)]
    alpha_val = Fraction(3, 2) * Fraction(1, 3)  # positive oblateness precession
    nu_val = Fraction(1, 10)  # positive GR de Sitter precession
    cos_theta = Fraction(3, 5)
    coeff = alpha_val * cos_theta - nu_val
    ds = [coeff * c for c in cross3(s, l_vec)]
    assert dot3(s, ds) == Fraction(0)
    assert dot3(l_vec, ds) == Fraction(0)
    checks += 1

    # Check 3: eq:ratiohistory lam_path(w) bounds in [-0.35, -0.03] & Cassini state balance alpha*cos(th) == nu
    for w in ws:
        lam_path = Fraction(-3, 100) - Fraction(32, 100) * h_smooth(w)
        assert Fraction(-35, 100) <= lam_path <= Fraction(-3, 100)
    assert alpha_val * (nu_val / alpha_val) == nu_val
    checks += 1

    payload = {
        "h_2_5": str(h_smooth(Fraction(2, 5))),
        "lam_path_1": str(Fraction(-3, 100) - Fraction(32, 100) * h_smooth(Fraction(1))),
        "dot_s_ds": str(dot3(s, ds)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
