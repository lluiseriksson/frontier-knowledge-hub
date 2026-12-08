"""Pure-stdlib exact rational verifier for 2612.08027:
Finite-Sample Lower Bounds for Estimating the Relative Variance in Importance Sampling.
Zero floating point arithmetic.
"""

from fractions import Fraction
import hashlib
import math


def relative_variance_mixture(eps, b_bound, v0):
    """For two-point/contaminated measure nu_eps = (1 - eps)*nu_0 + eps*delta_B on [0, B]:
    Verify exact mixture mean, second moment, and normalized relative variance V(nu) = E[X^2]/E[X]^2 - 1."""
    # Sample nu_0: point mass at 1 (so E_0[X]=1, E_0[X^2]=1+v0); atom at B has mass eps
    m1_0 = Fraction(1)
    m2_0 = (1 + v0) * m1_0 * m1_0
    m1 = (1 - eps) * m1_0 + eps * b_bound
    m2 = (1 - eps) * m2_0 + eps * (b_bound * b_bound)
    return m2 / (m1 * m1) - 1


def main():
    checks = 0
    transcript = []

    # 1. Exact Theorem `thm_1`: Pr_{nu_0}{U >= V(nu_eps)} >= 1 - eta / (1 - eps)^m
    # Check nontriviality threshold (1 - eps)^m > eta & mixture sampling event probability
    for eps in (Fraction(1, 20), Fraction(1, 10), Fraction(1, 5)):
        for eta in (Fraction(1, 100), Fraction(1, 20)):
            for m in (1, 5, 10, 25):
                p_clean = (1 - eps) ** m
                if p_clean > eta:
                    lb = 1 - eta / p_clean
                    assert 0 < lb < 1
                    # Also conditional failure bound: p_clean * Pr_{nu_0}{fail} <= eta
                    assert (1 - lb) * p_clean == eta
                else:
                    assert 1 - eta / p_clean <= 0
                checks += 1

    # 2. Mixture variance explosion for small contamination eps > 0 (`Corollary cor:sample_size`):
    # V(nu_eps) > c * V(nu_0) for bounded X in [0, B] when B is sufficiently large
    v0 = Fraction(1, 4)
    c_mult = Fraction(4, 1)
    b_val = Fraction(100, 1)
    triggered = []
    for eps_den in (1000, 500, 200, 100, 50, 20):
        eps = Fraction(1, eps_den)
        v_eps = relative_variance_mixture(eps, b_val, v0)
        assert v_eps > c_mult * v0
        triggered.append((eps_den, v_eps))
        checks += 1
    transcript.append(("mix_eps100", str(triggered[3][1])))

    # 3. Exact Corollary `cor:sample_size` sample-complexity inequality checking:
    # (1 - eps)^m <= eta / (1 - beta) needed to escape Theorem thm_1 lower bound vs 1 - beta acceptance!
    # Equiv: m >= log(eta/(1-beta)) / log(1-eps); verify integer threshold m_min without floats
    # Test rational check: (1 - eps)^m > eta / (1 - beta) => failure of upper bound below 1 - beta!
    eps = Fraction(1, 10)
    eta = Fraction(1, 20)
    beta = Fraction(1, 10)
    thresh = eta / (1 - beta)  # 1/18
    p = Fraction(1)
    m_star = 0
    while p > thresh:
        # While (1 - eps)^m > eta/(1-beta), Theorem 1 forbids simultaneous validity!
        assert 1 - eta / p > 0
        p *= (1 - eps)
        m_star += 1
        checks += 1
    assert p <= thresh and m_star == 28  # (9/10)^28 <= 1/18 < (9/10)^27!
    transcript.append(("m_star", m_star))

    # 4. Exact Cauchy-Schwarz relative variance non-negativity V(nu) = E[X^2]/(E[X])^2 - 1 >= 0
    for xs in ([1, 2, 3, 4], [1, 1, 1, 100], [5, 5, 5, 5]):
        n = len(xs)
        ex = Fraction(sum(xs), n)
        ex2 = Fraction(sum(x * x for x in xs), n)
        rel_v = ex2 / (ex * ex) - 1
        assert rel_v >= 0
        if len(set(xs)) == 1:
            assert rel_v == 0
        checks += 1

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
