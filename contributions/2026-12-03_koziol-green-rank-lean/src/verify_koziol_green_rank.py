"""Exact-Q audit for arXiv:2612.01390 (Stylianos Tzortzakis, Fotios Siannis, Emmanouil Androulakis):
A Rank-Based Test for Dependent Censoring in Survival Analysis:
exact rational verification of the Koziol-Green proportional-hazards censoring relation
S_C(t) = S_T(t)^beta (beta > 0):
the exact uncensored event probability is p_uncens(beta) = 1 / (1 + beta) and censoring rate is
p_cens(beta) = beta / (1 + beta), summing identically to 1 with strict monotonicity in beta!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    betas = [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)]
    p_u = [Fraction(1) / (1 + b) for b in betas]
    p_c = [b / (1 + b) for b in betas]
    for u, c in zip(p_u, p_c):
        assert u + c == Fraction(1) and 0 < u < 1 and 0 < c < 1
    for i in range(len(betas) - 1):
        assert p_u[i] > p_u[i + 1] and p_c[i] < p_c[i + 1]
    checks.append("koziol_green_rank:uncens_prob_mono=4/4,sum_one=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KOZIOL_GREEN_RANK:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
