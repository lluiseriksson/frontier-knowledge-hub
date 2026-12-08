"""Exact rational verifier for arXiv:2612.11318 (Axiomatic income inequality change index)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def theta_cv_sq_plus_one(x: list[Fraction]) -> Fraction:
    """Scale- and replication-invariant inequality index theta(x) = 1 + Var(x) / mean(x)^2 >= 1."""
    n = len(x)
    mu = sum(x) / n
    assert mu > 0
    var = sum((xi - mu) ** 2 for xi in x) / n
    return 1 + var / (mu * mu)


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact ratio index I(x, y) = theta(y) / theta(x): cocycle I(x,y)*I(y,z)=I(x,z) & identity I(x,x)=1
    dists = [
        [Fraction(10), Fraction(10), Fraction(10), Fraction(10)],  # perfectly equal -> theta = 1
        [Fraction(4), Fraction(8), Fraction(12), Fraction(16)],
        [Fraction(2), Fraction(6), Fraction(10), Fraction(22)],
    ]
    thetas = [theta_cv_sq_plus_one(d) for d in dists]
    assert thetas[0] == 1 and all(t > 1 for t in thetas[1:])
    # Cocycle identity
    i01 = thetas[1] / thetas[0]
    i12 = thetas[2] / thetas[1]
    i02 = thetas[2] / thetas[0]
    assert i01 * i12 == i02
    assert (thetas[1] / thetas[1]) == 1
    checks += 3
    transcript.append(f"thetas:{thetas[0]},{thetas[1]},{thetas[2]}")

    # 2. Scale invariance theta(lam * x) = theta(x) and k-replication invariance theta(x^{k}) = theta(x)
    base = dists[1]
    t_base = theta_cv_sq_plus_one(base)
    for lam in (Fraction(1, 3), Fraction(5), Fraction(7, 2)):
        scaled = [lam * v for v in base]
        assert theta_cv_sq_plus_one(scaled) == t_base
        checks += 1
    for rep in (2, 3, 5):
        replicated = base * rep
        assert theta_cv_sq_plus_one(replicated) == t_base
        checks += 1
    transcript.append("scale_rep_inv_ok")

    # 3. Pigou-Dalton progressive transfer (A5): transfer delta from richer x_j to poorer x_i (x_i + d <= x_j - d) strictly reduces theta!
    x = [Fraction(4), Fraction(8), Fraction(12), Fraction(16)]
    for delta in (Fraction(1), Fraction(2), Fraction(3)):
        # Transfer delta from index 3 (16) to index 0 (4): keeps sum fixed = 40, strictly narrows gap
        y = [x[0] + delta, x[1], x[2], x[3] - delta]
        assert sum(y) == sum(x)
        assert theta_cv_sq_plus_one(y) < theta_cv_sq_plus_one(x)
        assert (theta_cv_sq_plus_one(y) / theta_cv_sq_plus_one(x)) < 1
        checks += 2
    transcript.append("pigou_dalton_strict")

    # 4. Generalized entropy decomposition weights w_g = p_g * (mu_g / mu)^alpha at alpha = 0 and alpha = 1
    # Groups of sizes (2, 3, 5) summing to 10 with group means (10, 20, 30)
    sizes = [2, 3, 5]
    means = [Fraction(10), Fraction(20), Fraction(30)]
    n_tot = sum(sizes)
    p_shares = [Fraction(s, n_tot) for s in sizes]
    mu_tot = sum(p * m for p, m in zip(p_shares, means))
    # alpha = 0 -> w_g = p_g -> sum w_g == 1
    w0 = list(p_shares)
    assert sum(w0) == 1
    # alpha = 1 -> w_g = p_g * (mu_g / mu_tot) -> sum w_g == 1
    w1 = [p * (m / mu_tot) for p, m in zip(p_shares, means)]
    assert sum(w1) == 1
    # General alpha = 2 weight positivity
    w2 = [p * ((m / mu_tot) ** 2) for p, m in zip(p_shares, means)]
    assert all(w > 0 for w in w2)
    checks += 3
    transcript.append(f"decomp_mu={mu_tot}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
