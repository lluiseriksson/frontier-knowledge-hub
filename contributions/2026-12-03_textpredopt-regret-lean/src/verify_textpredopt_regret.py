"""Exact-Q audit for arXiv:2612.02419 (Tinghan Ye, Pascal Van Hentenryck):
TextPredOpt: A Testbed for LLM Predict-then-Optimize with Textual Information:
exact rational construction proving lower MSE prediction loss can strictly INCREASE decision regret
(matching TextPredOpt's empirical finding where sentence embeddings lower pred loss yet raise regret 22%-61%)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # True cost vector c* = (10, 11) (optimal choice is item 0 with cost 10):
    # Predictor A: c_A = (12, 14) -> MSE = ((12-10)^2 + (14-11)^2)/2 = 13/2, chooses argmin = 0 -> regret = 0!
    # Predictor B: c_B = (11, 10) -> MSE = ((11-10)^2 + (10-11)^2)/2 = 1 < 13/2, chooses argmin = 1 -> regret = 11 - 10 = 1 > 0!
    c_star = (Fraction(10), Fraction(11))
    c_A = (Fraction(12), Fraction(14))
    c_B = (Fraction(11), Fraction(10))
    mse_A = ((c_A[0] - c_star[0])**2 + (c_A[1] - c_star[1])**2) / 2
    mse_B = ((c_B[0] - c_star[0])**2 + (c_B[1] - c_star[1])**2) / 2
    reg_A = c_star[0 if c_A[0] <= c_A[1] else 1] - min(c_star)
    reg_B = c_star[0 if c_B[0] <= c_B[1] else 1] - min(c_star)
    assert mse_B < mse_A and reg_B > reg_A
    checks.append(f"textpredopt_regret:mse_B={mse_B}<mse_A={mse_A},reg_B={reg_B}>reg_A={reg_A}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TEXTPREDOPT_REGRET:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
