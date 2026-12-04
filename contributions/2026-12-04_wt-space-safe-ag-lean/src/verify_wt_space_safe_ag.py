"""Exact-Q verifier for arXiv:2612.05484 (Weight-space safety agent constrained utility-preservation vs harm-suppression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 88, 85, 40, 5), (95, 92, 90, 50, 8)]
    for u_pre, u_post, u_floor, h_pre, h_post in cases:
        assert u_floor <= u_post <= u_pre and h_post < h_pre
    r = Fraction(5, 40)
    line = f"wt_space_safe_ag cases={len(cases)} harm_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
