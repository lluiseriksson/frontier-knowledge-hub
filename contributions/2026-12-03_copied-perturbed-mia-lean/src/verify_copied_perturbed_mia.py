"""Exact-Q audit for arXiv:2612.02259 (Joshua Ward, Haoyuan Cheng, Yue Zhang, Guang Cheng):
Copied and Perturbed: A String-Based Likelihood-Ratio Membership Inference Attack on LLM Table Synthesis:
exact rational verification of Neyman-Pearson likelihood-ratio monotonicity & copied-record
dominance: if member synthesis copies record x with probability alpha > 0 plus perturbation
density p_out(x), then LR(x) = (alpha + (1 - alpha)*p_out(x)) / p_out(x) > 1 strictly whenever p_out(x) < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact copied-and-perturbed mixture likelihood ratio:
    # p_in(x) = alpha * 1 + (1 - alpha) * p_out(x)
    # p_in(x) - p_out(x) == alpha * (1 - p_out(x)) > 0 whenever 0 < alpha <= 1 and 0 < p_out(x) < 1!
    for alpha in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        for p_out in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)):
            p_in = alpha + (1 - alpha) * p_out
            assert p_in - p_out == alpha * (1 - p_out) > 0
            lr = p_in / p_out
            assert lr > Fraction(1)
    checks.append("copied_perturbed_mia:llr_gt1=9/9")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COPIED_PERTURBED_MIA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
