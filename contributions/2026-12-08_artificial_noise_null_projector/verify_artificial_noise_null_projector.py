"""Zero-float exact-Q verifier for arXiv:2612.11376 (Artificial Noise Null Projector)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_vec(a: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a))]


def build_p_perp(h: list[Fraction]) -> list[list[Fraction]]:
    n = len(h)
    norm2 = sum(x * x for x in h)
    assert norm2 > 0
    return [
        [(Fraction(1) if i == j else Fraction(0)) - h[i] * h[j] / norm2 for j in range(n)]
        for i in range(n)
    ]


def main() -> None:
    configs = [
        ([Fraction(3, 1), Fraction(4, 1)], [[Fraction(2), Fraction(1, 2)], [Fraction(1, 2), Fraction(3)]]),
        ([Fraction(1), Fraction(2), Fraction(2)], [[Fraction(3), Fraction(0), Fraction(1)], [Fraction(0), Fraction(2), Fraction(0)], [Fraction(1), Fraction(0), Fraction(4)]]),
        ([Fraction(1), Fraction(0), Fraction(-1)], [[Fraction(1), Fraction(1, 3), Fraction(0)], [Fraction(1, 3), Fraction(2), Fraction(1, 3)], [Fraction(0), Fraction(1, 3), Fraction(1)]]),
    ]
    digests = []
    for h, q_tilde in configs:
        p = build_p_perp(h)
        n = len(h)
        # P^2 = P, P h = 0, tr(P) = n - 1
        p2 = mat_mul(p, p)
        assert p2 == p
        ph = mat_vec(p, h)
        assert all(x == Fraction(0) for x in ph)
        assert sum(p[i][i] for i in range(n)) == Fraction(n - 1)
        num = mat_mul(mat_mul(p, q_tilde), p)
        tr = sum(num[i][i] for i in range(n))
        assert tr > 0
        q = [[num[i][j] / tr for j in range(n)] for i in range(n)]
        assert sum(q[i][i] for i in range(n)) == Fraction(1)
        qh = mat_vec(q, h)
        assert all(x == Fraction(0) for x in qh)
        digests.append({"tr_q_num": f"{tr.numerator}/{tr.denominator}", "q00": f"{q[0][0].numerator}/{q[0][0].denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(configs)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
