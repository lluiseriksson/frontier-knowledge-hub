"""Exact-Q verifier for finite-sample split-conformal coverage bounds & nested-mask quantile monotonicity (arXiv:2612.02928)."""
from fractions import Fraction
import hashlib

def ceil_div(a, b):
    return (a + b - 1) // b

def main():
    lines = []
    ok = True

    # 1. Exact split-conformal finite-sample coverage guarantee:
    # k = ceil((n + 1)*(1 - alpha)) -> 1 - alpha <= k / (n + 1) < (1 - alpha) + 1 / (n + 1)
    cov_ok = True
    for n in [9, 19, 49, 99, 199]:
        for alpha in [Fraction(1, 20), Fraction(1, 10), Fraction(1, 5)]:
            one_minus_a = 1 - alpha
            # k = ceil((n+1)*(1 - alpha))
            k = ceil_div((n + 1) * one_minus_a.numerator, one_minus_a.denominator)
            cov = Fraction(k, n + 1)
            if not (one_minus_a <= cov < one_minus_a + Fraction(1, n + 1)):
                cov_ok = False
    ok &= cov_ok
    lines.append(f"split_conformal_finite_sample_coverage_15cases={cov_ok}")

    # 2. Nested modality-mask calibration monotonicity:
    # Given sorted calibration scores s_1 <= ... <= s_n, a stricter confidence (larger k1 <= k2) gives nested intervals
    scores = [Fraction(k, 10) for k in [1, 2, 3, 4, 5, 6, 7, 8, 9]]  # n = 9
    # alpha = 1/5 -> k = ceil(10 * 4/5) = 8 -> q = 8/10; alpha = 1/10 -> k = ceil(10 * 9/10) = 9 -> q = 9/10
    q_80 = scores[7]
    q_90 = scores[8]
    nest_ok = (q_80 == Fraction(4, 5) and q_90 == Fraction(9, 10) and q_80 <= q_90)
    ok &= nest_ok
    lines.append(f"nested_conformal_quantile_monotonicity: q80={q_80} <= q90={q_90} ok={nest_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
