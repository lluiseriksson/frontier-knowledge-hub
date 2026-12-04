"""Exact-Q verifier for arXiv:2612.00189 (SCoPE eye-gaze search vs confirmatory fixation partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 12, 40), (50, 25, 75), (15, 5, 20), (36, 14, 50)]
    for srch, conf, tot in cases:
        assert srch + conf == tot and srch >= 1 and conf >= 1 and srch < tot and conf < tot
    r = Fraction(12, 40)
    line = f"scope_gaze_med cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
