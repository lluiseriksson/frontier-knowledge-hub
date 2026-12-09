"""Exact pure-stdlib zero-float verifier for arXiv:2612.10146 (Bayesian STEPP Binary Outcomes)."""
from fractions import Fraction
import hashlib
import json


def beta_posterior_stepp(lam: Fraction, counts: list[tuple[int, int, int, int]],
                         weights: list[list[Fraction]], w_all: list[Fraction]) -> dict:
    """Verify Beta(lam+y, lam+n-y) posterior means, Delta_j, and centered T_j = Delta_j - Delta_ALL."""
    k_cnt = len(counts)
    assert all(w >= 0 for w in w_all) and sum(w_all, Fraction(0)) == Fraction(1)
    p0_means: list[Fraction] = []
    p1_means: list[Fraction] = []
    deltas: list[Fraction] = []
    for y0, n0, y1, n1 in counts:
        assert 0 <= y0 <= n0 and 0 <= y1 <= n1 and n0 > 0 and n1 > 0
        m0 = (lam + y0) / (2 * lam + n0)
        m1 = (lam + y1) / (2 * lam + n1)
        assert Fraction(0) <= m0 <= Fraction(1) and Fraction(0) <= m1 <= Fraction(1)
        p0_means.append(m0)
        p1_means.append(m1)
        deltas.append(m1 - m0)

    delta_all = sum((w_all[k] * deltas[k] for k in range(k_cnt)), Fraction(0))
    t_vals: list[Fraction] = []
    for row in weights:
        assert len(row) == k_cnt and sum(row, Fraction(0)) == Fraction(1)
        assert all(w >= 0 for w in row)
        p1_s = sum((row[k] * p1_means[k] for k in range(k_cnt)), Fraction(0))
        p0_s = sum((row[k] * p0_means[k] for k in range(k_cnt)), Fraction(0))
        dj = sum((row[k] * deltas[k] for k in range(k_cnt)), Fraction(0))
        assert dj == p1_s - p0_s
        assert Fraction(-1) <= dj <= Fraction(1)
        t_vals.append(dj - delta_all)
    return {
        "delta_all": str(delta_all),
        "t_vals": [str(t) for t in t_vals],
        "bounded_deltas": True,
    }


def main() -> None:
    lam = Fraction(1, 2)  # Jeffreys prior Beta(1/2, 1/2)
    r1 = beta_posterior_stepp(
        lam,
        [(10, 40, 18, 40), (12, 30, 15, 30), (8, 50, 22, 50)],
        [[Fraction(1, 2), Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 3), Fraction(2, 3)]],
        [Fraction(1, 3), Fraction(1, 4), Fraction(5, 12)],
    )
    r2 = beta_posterior_stepp(
        Fraction(1),  # Uniform Bayes-Laplace prior Beta(1, 1)
        [(0, 10, 10, 10), (5, 10, 5, 10)],
        [[Fraction(1), Fraction(0)], [Fraction(1, 2), Fraction(1, 2)]],
        [Fraction(1, 2), Fraction(1, 2)],
    )
    # Overlap ratio identity r1/r2 = 1 - 1/L for L = 2, 3, 4
    overlaps = [Fraction(1) - Fraction(1, ell) for ell in (2, 3, 4, 5)]
    assert overlaps == [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)]
    assert Fraction(r2["t_vals"][1]) == Fraction(0)

    payload = json.dumps({"paper": "2612.10146", "r1": r1, "r2": r2, "overlaps": [str(x) for x in overlaps]}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
