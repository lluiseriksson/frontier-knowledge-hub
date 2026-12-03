"""Exact-Q verifier for CART/honest-tree ANOVA split impurity reduction & bagging variance averaging (arXiv:2612.02974)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact CART / Regression-Tree ANOVA Split Impurity Reduction:
    # Parent set S = L U R: MSE(S) - (p_L*MSE(L) + p_R*MSE(R)) == p_L * p_R * (mu_L - mu_R)^2 >= 0!
    L = [Fraction(1), Fraction(2), Fraction(3)]
    R = [Fraction(6), Fraction(8)]
    S = L + R
    mu_L = sum(L) / len(L)
    mu_R = sum(R) / len(R)
    mu_S = sum(S) / len(S)
    mse = lambda xs, m: sum((x - m) ** 2 for x in xs) / len(xs)
    pL, pR = Fraction(len(L), len(S)), Fraction(len(R), len(S))
    gain = mse(S, mu_S) - (pL * mse(L, mu_L) + pR * mse(R, mu_R))
    between = pL * pR * ((mu_L - mu_R) ** 2)
    anova_ok = (gain == between and gain == Fraction(6) and gain > 0)
    ok &= anova_ok
    lines.append(f"cart_anova_split_reduction: gain={gain} pL*pR*(muL-muR)^2={between} ok={anova_ok}")

    # 2. Honest Forest / Bagging variance reduction for B trees with pairwise correlation rho in [0, 1]:
    # Var(bar_T) / sigma^2 = rho + (1 - rho) / B <= 1, strictly decreasing in B for rho < 1!
    rho = Fraction(1, 4)
    ratios = [rho + (1 - rho) / B for B in [1, 2, 4, 8, 16]]
    bag_ok = (ratios[0] == 1 and ratios[-1] == Fraction(19, 64) and
              all(ratios[i] > ratios[i + 1] for i in range(len(ratios) - 1)))
    ok &= bag_ok
    lines.append(f"honest_forest_bagging_var_ratios={[str(r) for r in ratios]} monotone_decrease={bag_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
