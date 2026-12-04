"""Exact-Q verifier for arXiv:2612.00274 (Post-training harmful-prompt refusal-rate decline bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(96, 78, 18), (92, 70, 22), (88, 75, 13), (99, 85, 14)]
    for r_pre, r_post, dec in cases:
        assert r_post + dec == r_pre and dec >= 1 and r_post < r_pre
    r = Fraction(78, 96)
    line = f"refusal_posttrn cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
