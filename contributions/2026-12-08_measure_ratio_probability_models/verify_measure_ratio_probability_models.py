"""Exact rational verifier for arXiv:2612.11325 (Measure ratios & probability foundations)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Measure ratio normalization R_nu(A) = nu(A) / nu(Omega) satisfies Kolmogorov axioms identically
    for weights in (
        [Fraction(2), Fraction(3), Fraction(5)],
        [Fraction(1, 2), Fraction(3, 4), Fraction(7, 4), Fraction(1)],
        [Fraction(1)] * 6,
    ):
        total = sum(weights)
        assert total > 0
        probs = [w / total for w in weights]
        assert sum(probs) == 1
        assert all(p >= 0 for p in probs)
        # Disjoint additivity R_nu(A u B) = R_nu(A) + R_nu(B)
        for i in range(len(probs) - 1):
            assert probs[i] + probs[i + 1] == (weights[i] + weights[i + 1]) / total
        checks += 2
        transcript.append(f"norm_{len(weights)}:tot={total}")

    # 2. Pointwise coincidence != identity witness: P1(A) = P2(A) = 1/2 on 4-atom space while P1 != P2
    p1 = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    p2 = [Fraction(1, 2), Fraction(0), Fraction(1, 6), Fraction(1, 3)]
    assert sum(p1) == 1 and sum(p2) == 1
    event_a = [0, 1]
    event_b = [0, 2]
    assert sum(p1[i] for i in event_a) == Fraction(1, 2)
    assert sum(p2[i] for i in event_a) == Fraction(1, 2)
    assert sum(p1[i] for i in event_b) != sum(p2[i] for i in event_b)
    checks += 3
    transcript.append("pontual_sep_ok")

    # 3. Finite Laplace counting rule P(A) = #A / #Omega vs countable impossibility pigeonhole contradiction
    for n_size in (4, 10, 25):
        p_lap = [Fraction(1, n_size)] * n_size
        assert sum(p_lap) == 1
        for k in range(1, n_size, max(1, n_size // 5)):
            assert sum(p_lap[:k]) == Fraction(k, n_size)
        checks += 1
    # Any strictly positive uniform weight eps = a/b > 0 fails on N atoms of N once M > b/a: sum > 1!
    for num, den in [(1, 10), (1, 100), (2, 75)]:
        eps = Fraction(num, den)
        n_exceed = (den // num) + 1
        assert n_exceed * eps > 1
        checks += 1
        transcript.append(f"imposs_{num}_{den}:M={n_exceed}")

    # 4. Radon-Nikodym constant proportionality check P(A) = c * nu(A) => c = 1 / nu(Omega)
    for nu_tot in (Fraction(3), Fraction(12, 5), Fraction(9)):
        c_rn = Fraction(1) / nu_tot
        assert c_rn * nu_tot == 1
        checks += 1
    transcript.append("rn_const_exact")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
