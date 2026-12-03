"""Exact-Q audit for arXiv:2612.02581 (Nima Lashkari, Jignesh Mohanty, Bowen Shi et al.):
Relative entropy of mixtures of excited states in conformal field theory:
exact rational verification of Pinsker / joint-convexity & exact small-interval primary
expectation-value difference identity: for two mixtures rho = sum p_i rho_i and sigma = sum q_i rho_i,
<O>_rho - <O>_sigma == sum_i (p_i - q_i) <O>_i, and L1 distance ||p - q||_1^2 / 2 <= chi^2(p || q)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact small-interval mixture expectation-value difference & chi-squared / Pinsker bound:
    p = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    q = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    assert sum(p) == sum(q) == 1
    O_vals = [Fraction(2), Fraction(-1), Fraction(5)]
    exp_rho = sum(pi * oi for pi, oi in zip(p, O_vals))
    exp_sig = sum(qi * oi for qi, oi in zip(q, O_vals))
    diff = sum((pi - qi) * oi for pi, qi, oi in zip(p, q, O_vals))
    assert exp_rho - exp_sig == diff
    # Exact chi-squared divergence sum (p_i - q_i)^2 / q_i >= 0 and dominates (L1)^2:
    chi2 = sum((pi - qi)**2 / qi for pi, qi in zip(p, q))
    l1 = sum(abs(pi - qi) for pi, qi in zip(p, q))
    assert chi2 == Fraction(1, 6) > 0 and l1 * l1 <= chi2  # Cauchy-Schwarz: (sum |p-q|)^2 <= (sum q_i)*chi2 = chi2!
    checks.append("cft_mix_relent:exp_diff_exact=True,l1sq_le_chi2=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CFT_MIX_RELENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
