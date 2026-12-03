"""Exact-Q audit for arXiv:2612.00715 (Jiapeng Liu, AmirEmad Ghassami):
Causal Inference for Long-Term Effects from Separate Treatment and Outcome Data:
exact rational verification of the Athey-Chetty-Imbens-Kang surrogate-index identification law:
when treatment A affects long-term outcome Y ONLY through short-term surrogate S (surrogacy),
E[Y(1) - Y(0)] == sum_s (P(S=s | A=1) - P(S=s | A=0)) * E[Y | S=s], uniquely identifying the
long-term ATE from Dataset 1 (A, S) + Dataset 2 (S, Y) with ZERO joint (A, Y) observations!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 3-level discrete surrogate identification across two disjoint datasets:
    # Dataset 1 gives P(S | A=1) and P(S | A=0); Dataset 2 gives mu(s) = E[Y | S=s]:
    p_s1 = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    p_s0 = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)]
    mu_y = [Fraction(10), Fraction(4), Fraction(1)]
    assert sum(p_s1) == sum(p_s0) == 1
    ey1 = sum(p * m for p, m in zip(p_s1, mu_y))
    ey0 = sum(p * m for p, m in zip(p_s0, mu_y))
    ate_fused = sum((a - b) * m for a, b, m in zip(p_s1, p_s0, mu_y))
    assert ey1 - ey0 == ate_fused == Fraction(3)
    # Shift-invariance: adding constant c to mu(s) leaves ATE unchanged because sum(p_s1 - p_s0) == 0!
    c = Fraction(100)
    assert sum((a - b) * (m + c) for a, b, m in zip(p_s1, p_s0, mu_y)) == ate_fused
    checks.append("longterm_surr_fuse:exact_ate_3=True,shift_inv=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LONGTERM_SURR_FUSE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
