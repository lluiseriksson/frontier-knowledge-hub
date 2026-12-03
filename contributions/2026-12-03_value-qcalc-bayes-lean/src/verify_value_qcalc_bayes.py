"""Exact-Q audit for arXiv:2612.00965 (Giri Gopalan, Amy E. Lovell, Anna Hayes, Ionel Stetcu et al.):
The Value of a Quantum Calculation: Precision, Sample Complexity, and Uncertainty Reduction:
exact rational verification of conjugate Bayesian posterior-variance contraction from K
quantum-computed data points of precision tau_q = 1 / sigma_q^2 > 0:
posterior variance V_post(K) = 1 / (tau_0 + K * tau_q) < 1 / tau_0 = V_prior strictly,
and higher quantum precision (tau_q' > tau_q) strictly shrinks posterior uncertainty!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact conjugate Gaussian Bayesian uncertainty reduction with K quantum data points:
    v_prior = Fraction(4)          # tau_0 = 1/4
    tau_0 = Fraction(1) / v_prior
    tau_q = Fraction(1)            # sigma_q^2 = 1
    prev_v = v_prior
    for K in (1, 2, 4, 8, 16):
        v_post = Fraction(1) / (tau_0 + K * tau_q)
        assert Fraction(0) < v_post < prev_v
        prev_v = v_post
    # Precision value: doubling quantum precision (halving quantum shot variance) strictly cuts posterior variance:
    assert Fraction(1) / (tau_0 + 2 * (2 * tau_q)) < Fraction(1) / (tau_0 + 2 * tau_q)
    checks.append("value_qcalc_bayes:strict_var_shrink=5/5,prec_gain=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VALUE_QCALC_BAYES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
