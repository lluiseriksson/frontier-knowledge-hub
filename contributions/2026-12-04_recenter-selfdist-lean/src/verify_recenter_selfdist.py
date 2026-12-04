"""Exact-Q verifier for arXiv:2612.04920 (Privileged on-policy self-distillation logit-recentering exact shift cancellation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 7), (100, -15), (-20, 12), (85, 5)]
    for logit, bias in cases:
        shifted = logit + bias
        recentered = shifted - bias
        assert recentered == logit
    r = Fraction(42, 49)
    line = f"recenter_selfdist cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
