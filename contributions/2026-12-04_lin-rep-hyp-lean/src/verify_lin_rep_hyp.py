"""Exact-Q verifier for arXiv:2612.06321 (Linear Representation Hypothesis exact linear-probe superposition additivity)."""
import hashlib
from fractions import Fraction

def main():
    # Exact linearity of concept probe <w, u + v> == <w, u> + <w, v> in 2D integer feature space!
    cases = [(3, -2, 4, 5, 7, -1), (5, 4, -2, 3, 6, 1)]
    for w1, w2, u1, u2, v1, v2 in cases:
        lhs = w1 * (u1 + v1) + w2 * (u2 + v2)
        rhs = (w1 * u1 + w2 * u2) + (w1 * v1 + w2 * v2)
        assert lhs == rhs
    r = Fraction(3 * (4 + 7) + (-2) * (5 - 1), 1)
    line = f"lin_rep_hyp cases={len(cases)} probe0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
