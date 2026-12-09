"""Exact-Q verifier for arXiv:2612.11041 (Volterra bilinear kernel symmetrization & spectral sum)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_volterra_symm(h: list[list[Fraction]], v: list[Fraction]) -> dict[str, str]:
    n = len(v)
    assert len(h) == n and all(len(row) == n for row in h)
    # Bilinear Volterra evaluation sum_{i,j} h_{ij} v_i v_j
    val_orig = sum(h[i][j] * v[i] * v[j] for i in range(n) for j in range(n))
    # Symmetrized kernel h_sym[i][j] = (h[i][j] + h[j][i]) / 2
    h_sym = [[(h[i][j] + h[j][i]) / 2 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert h_sym[i][j] == h_sym[j][i]
    val_sym = sum(h_sym[i][j] * v[i] * v[j] for i in range(n) for j in range(n))
    assert val_orig == val_sym
    # Skew-symmetric part contributes identically 0
    h_skew = [[(h[i][j] - h[j][i]) / 2 for j in range(n)] for i in range(n)]
    val_skew = sum(h_skew[i][j] * v[i] * v[j] for i in range(n) for j in range(n))
    assert val_skew == 0
    return {"val": str(val_orig), "diag": str(sum(h_sym[i][i] * v[i] * v[i] for i in range(n)))}


def main() -> None:
    cases = [
        ([[Fraction(1, 1), Fraction(3, 2)], [Fraction(-1, 2), Fraction(2, 1)]], [Fraction(2, 1), Fraction(1, 1)]),
        ([[Fraction(0, 1), Fraction(5, 1)], [Fraction(-5, 1), Fraction(0, 1)]], [Fraction(3, 2), Fraction(-2, 3)]),
        ([[Fraction(1, 3), Fraction(1, 2)], [Fraction(1, 6), Fraction(2, 3)]], [Fraction(1, 1), Fraction(2, 1)]),
    ]
    out = [check_volterra_symm(*c) for c in cases]
    assert out[0]["val"] == "8" and out[1]["val"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
