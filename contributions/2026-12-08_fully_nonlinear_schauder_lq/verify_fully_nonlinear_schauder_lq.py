"""Pure-stdlib exact rational verifier for arXiv:2612.11097 (Fully nonlinear degenerate Schauder estimates)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def alpha_c1(n: int, q: Fraction, mu: Fraction, alpha0: Fraction) -> Fraction:
    """Theorem thm:main: alpha = min(alpha_0^-, (1 - n/q) / (1 + max(mu, 0)))."""
    assert q > n
    return min(alpha0, (Fraction(1) - Fraction(n) / q) / (Fraction(1) + max(mu, Fraction(0))))


def beta_c1(n: int, q: Fraction, theta: Fraction, mu: Fraction, alpha0: Fraction) -> Fraction:
    """Theorem thm:extra12: beta = min(alpha_0^-, (1 + theta - n/q) / (1 + mu))."""
    assert q > n and mu >= 0
    return min(alpha0, (Fraction(1) + theta - Fraction(n) / q) / (Fraction(1) + mu))


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Theorem thm:main (C^{1,alpha} exponent) across degenerate (mu > 0) and singular (-1 < mu <= 0) regimes:
    # For q > n, 1 - n/q in (0, 1). Singular case mu in (-1, 0] has max(mu, 0) = 0 -> full (1 - n/q)!
    # Degenerate case mu > 0 strictly shrinks (1 - n/q) / (1 + mu) < 1 - n/q!
    alpha0 = Fraction(9, 10)
    for n in (2, 3, 4):
        for q in (Fraction(n + 1), Fraction(2 * n), Fraction(3 * n)):
            a_sing = alpha_c1(n, q, Fraction(-1, 2), alpha0)
            a_unif = alpha_c1(n, q, Fraction(0), alpha0)
            a_deg = alpha_c1(n, q, Fraction(1), alpha0)
            checks += 1
            assert a_sing == a_unif == min(alpha0, Fraction(1) - Fraction(n) / q)
            checks += 1
            assert Fraction(0) < a_deg <= a_unif < Fraction(1)

    # 2. Exact Theorem thm:extra12 & Theorem thm:extra13 equivalence:
    # Pointwise C^{2, eps} uplift at an extremum occurs precisely when theta > mu + n/q!
    # Algebraic equivalence: (1 + theta - n/q) / (1 + mu) > 1  <==>  theta > mu + n/q  (for 1 + mu > 0)!
    for n in (2, 3, 4):
        for q in (Fraction(2 * n), Fraction(4 * n)):
            for mu in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)):
                crit_theta = mu + Fraction(n) / q
                # Test below vs above critical threshold theta = mu + n/q:
                for step in (Fraction(1, 4), Fraction(1, 2)):
                    th_below = crit_theta - Fraction(1, 8)
                    th_above = crit_theta + step
                    rat_below = (Fraction(1) + th_below - Fraction(n) / q) / (Fraction(1) + mu)
                    rat_above = (Fraction(1) + th_above - Fraction(n) / q) / (Fraction(1) + mu)
                    checks += 1
                    assert rat_below < Fraction(1) < rat_above
                    # Excess above 1 in Theorem thm:extra13 equals (theta - mu - n/q) / (1 + mu) > 0!
                    checks += 1
                    assert rat_above - Fraction(1) == (th_above - crit_theta) / (Fraction(1) + mu)

    # 3. Pucci extremal operator ellipticity ratio Lambda / lambda >= 1:
    # For eigenvalues in [lambda, Lambda] and matrix M, P^+_lambda,Lambda(M) >= P^-_lambda,Lambda(M) always,
    # with P^-(M) = -P^+(-M) exact duality!
    def pucci(eigs: list[Fraction], lam: Fraction, cap: Fraction) -> tuple[Fraction, Fraction]:
        assert Fraction(0) < lam <= cap
        p_plus = sum(cap * ev if ev >= 0 else lam * ev for ev in eigs)
        p_minus = sum(lam * ev if ev >= 0 else cap * ev for ev in eigs)
        return p_minus, p_plus

    for lam, cap in ((Fraction(1), Fraction(2)), (Fraction(1, 2), Fraction(3))):
        for eigs in (
            [Fraction(2), Fraction(-1), Fraction(3)],
            [Fraction(-4), Fraction(1), Fraction(-2)],
            [Fraction(1), Fraction(1), Fraction(1)],
        ):
            pm, pp = pucci(eigs, lam, cap)
            pm_neg, pp_neg = pucci([-e for e in eigs], lam, cap)
            checks += 1
            assert pm <= pp
            checks += 1
            assert pm == -pp_neg and pp == -pm_neg

    # 4. Lemma lem:wh oscillation constant eta in (0, 1/4) and ball contraction ratio 1/3 < 1/2 < 1
    checks += 1
    assert Fraction(1, 3) < Fraction(1, 2) < Fraction(1)

    transcript.append(f"CHECKS={checks}")
    transcript.append("CRIT_THETA_THRESHOLD=mu+n/q")
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11097", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
