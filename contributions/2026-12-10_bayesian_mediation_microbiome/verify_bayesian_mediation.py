"""Exact zero-float verifier for arXiv:2612.09344 (Bayesian Mediation Analysis)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def matvec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def main() -> None:
    checks = 0

    # Check 1: eq:c4_agg_NIE_underlying and eq:c4_decomp_NIE_underlying exact pathwise decomposition
    B_a = [
        [Fraction(1, 2), Fraction(-1, 4)],
        [Fraction(3, 5), Fraction(2, 5)],
        [Fraction(-1, 5), Fraction(4, 5)],
    ]  # 3 mediators x 2 exposures
    beta_m = [Fraction(2, 3), Fraction(-1, 2), Fraction(3, 4)]
    beta_a = [Fraction(1, 3), Fraction(1, 2)]
    a = [Fraction(2), Fraction(1)]
    a_star = [Fraction(1), Fraction(-1)]
    diff_a = [x - y for x, y in zip(a, a_star)]
    # NIE(a, a*) = sum_im beta_m[im] * (B_a @ diff_a)[im]
    m_shift = matvec(B_a, diff_a)
    nie_agg = dot(beta_m, m_shift)
    nie_decomp = sum(diff_a[ia] * B_a[im][ia] * beta_m[im] for ia in range(2) for im in range(3))
    assert nie_agg == nie_decomp
    checks += 1

    # Check 2: NIE path-independence / transitivity NIE(a, b) + NIE(b, c) == NIE(a, c), antisymmetry, Total = Direct + Indirect
    b = [Fraction(3, 2), Fraction(0)]
    nie_ab = dot(beta_m, matvec(B_a, [x - y for x, y in zip(a, b)]))
    nie_bc = dot(beta_m, matvec(B_a, [x - y for x, y in zip(b, a_star)]))
    assert nie_ab + nie_bc == nie_agg
    nie_ba = dot(beta_m, matvec(B_a, [x - y for x, y in zip(b, a)]))
    assert nie_ab + nie_ba == Fraction(0)
    nde = dot(diff_a, beta_a)
    total_eff = nde + nie_agg
    assert total_eff == (dot(a, beta_a) + dot(beta_m, matvec(B_a, a))) - (dot(a_star, beta_a) + dot(beta_m, matvec(B_a, a_star)))
    checks += 1

    # Check 3: eq:c4_annotation latent-to-observed annotation X = Lambda M exact projection
    Lam = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(1, 3), Fraction(2, 3)],
    ]
    x_shift = matvec(Lam, m_shift)
    assert len(x_shift) == 2
    assert x_shift[0] == Fraction(1, 2) * (m_shift[0] + m_shift[1])
    checks += 1

    payload = {
        "nie_agg": str(nie_agg),
        "total_eff": str(total_eff),
        "x_shift_0": str(x_shift[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
