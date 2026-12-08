"""Exact-Q verifier for arXiv:2612.11039 (Neural FJSP Local Correction)."""
import hashlib
import json
from fractions import Fraction


def logistic_deriv(q: Fraction) -> Fraction:
    return q * (1 - q)


def h_rat(q: Fraction) -> Fraction:
    return -Fraction(1, 1) / q + Fraction(1, 1) / (1 - q)


def odds_ratio(q: Fraction) -> Fraction:
    return q / (1 - q)


def main() -> None:
    checks = 0

    # 1. Logistic derivative identity: 1/4 - q(1-q) = (q - 1/2)^2 >= 0
    pts = [Fraction(k, 10) for k in range(1, 10)] + [Fraction(1, 7), Fraction(5, 13)]
    for q in pts:
        g = logistic_deriv(q)
        gap = Fraction(1, 4) - g
        sq = (q - Fraction(1, 2)) * (q - Fraction(1, 2))
        assert gap == sq
        assert gap >= 0
        assert g > 0
        checks += 3

    # 2. Factor-2 threshold separation: 0 < q^dagger < Q^* < 1
    for d1, d2 in ((Fraction(4), Fraction(3)), (Fraction(10), Fraction(3)), (Fraction(7, 2), Fraction(5, 2))):
        q_dag = d2 / (2 * d1)
        q_star = d2 / d1
        assert 0 < q_dag
        assert q_star == 2 * q_dag
        assert q_dag < q_star < 1
        assert q_star - q_dag == q_dag
        checks += 4

    # 3. Rational potential kernel H_rat(q) antisymmetry and strict monotonicity
    for i, q1 in enumerate(pts):
        assert h_rat(q1) == (2 * q1 - 1) / (q1 * (1 - q1))
        assert h_rat(1 - q1) == -h_rat(q1)
        assert odds_ratio(q1) * odds_ratio(1 - q1) == 1
        checks += 3
        for q2 in pts:
            if q1 < q2:
                diff_h = h_rat(q2) - h_rat(q1)
                expected_h = (q2 - q1) / (q1 * q2) + (q2 - q1) / ((1 - q1) * (1 - q2))
                assert diff_h == expected_h
                assert diff_h > 0
                assert odds_ratio(q2) - odds_ratio(q1) == (q2 - q1) / ((1 - q1) * (1 - q2))
                checks += 3

    # 4. Rational softmax / Gibbs normalization and PIPS drift conservation
    for weights in (
        (Fraction(1), Fraction(2), Fraction(5)),
        (Fraction(3, 4), Fraction(5, 2), Fraction(7, 8), Fraction(1, 3)),
    ):
        total = sum(weights)
        probs = [w / total for w in weights]
        assert sum(probs) == 1
        # Target target distribution rho summing to 1
        n = len(weights)
        rho = [Fraction(1, n) for _ in range(n)]
        eta = Fraction(1, 5)
        drifts = [eta * (r - p) for r, p in zip(rho, probs)]
        # Sum of PIPS drifts vanishes identically when sum(rho) = sum(p) = 1
        assert sum(drifts) == 0
        for r, p, dz in zip(rho, probs, drifts):
            assert (r > p) == (dz > 0)
            assert (r < p) == (dz < 0)
            checks += 2
        checks += 2

    # 5. Constructive decrease coefficient kappa_dec = (d2 / 2) * (1 - xi_bar)
    for d2 in (Fraction(1, 2), Fraction(3, 4), Fraction(5)):
        for xi in (Fraction(0), Fraction(1, 3), Fraction(7, 8)):
            kappa = (d2 / 2) * (1 - xi)
            assert kappa > 0
            assert 2 * kappa == d2 * (1 - xi)
            checks += 2

    summary = {"paper": "arXiv:2612.11039", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
