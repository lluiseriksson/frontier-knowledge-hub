"""Exact-Q audit for arXiv:2612.00647 (Suin Kim, Haeun Moon):
A Signal Recovery Coefficient: Semiparametric Inference for Evaluating Alternatives to Clinical Measurements:
exact rational verification of the Law-of-Total-Variance signal recovery ratio
SRC = Var(E[Y | W]) / Var(E[Y | X]) in [0, 1] when candidate surrogate W is coarsened/noisy
relative to gold-standard clinical measurement X:
since E[Y | W] = E[E[Y | X] | W], Pythagorean variance decomposition gives
Var(E[Y | X]) == Var(E[Y | W]) + E[Var(E[Y | X] | W)] >= Var(E[Y | W]) => 0 <= SRC <= 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 4-state discrete verification of Law of Total Variance:
    # Gold standard X in {0, 1, 2, 3} with clinical expectation g(X) = [0, 2, 6, 8] (uniform prob 1/4 each);
    # Coarse candidate W merges {0, 1} -> w0 (mean 1) and {2, 3} -> w1 (mean 7):
    gX = [Fraction(0), Fraction(2), Fraction(6), Fraction(8)]
    mean_g = sum(gX) / 4  # 4
    var_gX = sum((x - mean_g)**2 for x in gX) / 4  # (16 + 4 + 4 + 16)/4 = 10
    # Conditional expectation given W: [1, 1, 7, 7]:
    gW = [Fraction(1), Fraction(1), Fraction(7), Fraction(7)]
    var_gW = sum((w - mean_g)**2 for w in gW) / 4  # (9 + 9 + 9 + 9)/4 = 9
    # Residual within-W variance E[Var(g(X) | W)]: [1, 1, 1, 1] -> mean = 1!
    e_var_resid = sum((x - w)**2 for x, w in zip(gX, gW)) / 4  # 1
    assert var_gX == var_gW + e_var_resid == Fraction(10)
    src = var_gW / var_gX
    assert src == Fraction(9, 10) and Fraction(0) <= src <= Fraction(1)
    checks.append("signal_recov_coeff:ltv_exact=10_eq_9p1,src=9/10")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SIGNAL_RECOV_COEFF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
