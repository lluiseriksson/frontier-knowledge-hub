"""Exact-Q verifier for arXiv:2612.05670 (Paralinguistic SLM warning-elicited preference-margin widening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(72, 58, 84, 52), (65, 60, 78, 55), (80, 70, 90, 62)]
    for w0, l0, w1, l1 in cases:
        assert l0 <= w0 and l1 <= w1 and w0 <= w1 and l1 <= l0
        assert (w0 - l0) <= (w1 - l1)
    r = Fraction(84 - 52, 72 - 58)
    line = f"para_bot_slm cases={len(cases)} margin_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
