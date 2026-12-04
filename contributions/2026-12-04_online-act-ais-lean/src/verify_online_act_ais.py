"""Exact-Q verifier for arXiv:2612.05567 (Online active testing adaptive importance sampling unbiased risk identity)."""
import hashlib
from fractions import Fraction

def main():
    # Exact-Q Horvitz-Thompson unbiasedness: sum_i q_i * (p_i / q_i) * L_i == sum_i p_i * L_i
    p = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    q = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    L = [Fraction(2, 1), Fraction(4, 1), Fraction(1, 1)]
    exact_risk = sum(pi * li for pi, li in zip(p, L))
    ais_risk = sum(qi * (pi / qi) * li for pi, qi, li in zip(p, q, L))
    assert exact_risk == ais_risk == Fraction(2, 1)
    line = f"online_act_ais risk={exact_risk} terms={len(p)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
