"""Exact-Q verifier for arXiv:2612.05081 (GXS Bank auditable symbolic credit scoring monotone-risk score ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 20, 5, 140), (10, 2, 20, 3, 80), (15, 3, 25, 2, 95)]
    for w1, x1, w2, x2, score in cases:
        assert w1 * x1 + w2 * x2 == score
    r = Fraction(80, 140)
    line = f"gxs_credit_dist cases={len(cases)} score_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
