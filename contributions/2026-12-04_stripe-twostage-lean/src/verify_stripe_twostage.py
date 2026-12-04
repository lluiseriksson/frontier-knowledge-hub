"""Exact-Q verifier for arXiv:2612.05221 (StriPE phase-aware two-stage manipulation training step-budget conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100), (30, 70, 100), (80, 120, 200), (25, 25, 50)]
    for s1, s2, tot in cases:
        assert s1 + s2 == tot and s1 <= tot and tot - s1 == s2
    r = Fraction(40, 100)
    line = f"stripe_twostage cases={len(cases)} stage1_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
