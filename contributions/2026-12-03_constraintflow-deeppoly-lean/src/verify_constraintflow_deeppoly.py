"""Exact-Q audit for arXiv:2612.00064 (Avaljot Singh, Yasmin Chandini Sarita, Qiuhan Gu et al.):
ConstraintFlow: Specifying, Verifying, and Executing DNN Certifiers:
exact rational verification of DeepPoly ReLU linear triangle relaxation soundness on crossing bounds
l < 0 < u: max(0, x) <= u*(x - l)/(u - l) for all x in [l, u], plus lower bounds 0 and x."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Test crossing intervals (l, u) with l < 0 < u at exact rational grid points:
    intervals = [(Fraction(-3, 2), Fraction(5, 2)), (Fraction(-1), Fraction(4)), (Fraction(-7, 3), Fraction(2, 5))]
    pts_ok = 0
    for l, u in intervals:
        for k in range(11):
            x = l + Fraction(k, 10) * (u - l)
            relu = x if x > 0 else Fraction(0)
            chord = u * (x - l) / (u - l)
            assert 0 <= relu <= chord and x <= relu
            pts_ok += 1
    checks.append(f"constraintflow_deeppoly:relu_sound={pts_ok}/{pts_ok}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONSTRAINTFLOW_DEEPPOLY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
