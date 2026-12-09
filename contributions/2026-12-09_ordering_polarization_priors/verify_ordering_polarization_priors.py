"""Exact-Q verifier for arXiv:2612.11102 (symplectic Kahler Lagrange compatibility)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_kahler_pair(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> dict[str, str]:
    u1, u2 = u
    v1, v2 = v
    omega = u1 * v2 - u2 * v1
    # Compatible J(v1, v2) = (-v2, v1), g_J(u, v) = omega(u, J v) = u1*v1 + u2*v2
    g_j = u1 * v1 + u2 * v2
    nu = u1 * u1 + u2 * u2
    nv = v1 * v1 + v2 * v2
    assert omega * omega + g_j * g_j == nu * nv
    # J-isometry: omega(J u, J v) = omega(u, v), g_J(J u, J v) = g_J(u, v)
    ju = (-u2, u1)
    jv = (-v2, v1)
    assert ju[0] * jv[1] - ju[1] * jv[0] == omega
    assert ju[0] * jv[0] + ju[1] * jv[1] == g_j
    return {"omega": str(omega), "g_j": str(g_j), "nu_nv": str(nu * nv)}


def main() -> None:
    cases = [
        ((Fraction(3, 2), Fraction(-1, 4)), (Fraction(2, 3), Fraction(5, 2))),
        ((Fraction(1, 3), Fraction(4, 3)), (Fraction(-4, 3), Fraction(1, 3))),
        ((Fraction(7, 5), Fraction(2, 5)), (Fraction(7, 5), Fraction(2, 5))),
    ]
    out = [check_kahler_pair(*c) for c in cases]
    assert out[1]["g_j"] == "0" and out[2]["omega"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
