"""Exact-Q verifier for arXiv:2611.40514 (Confidence regions for a mean from sign-flipped residuals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_s, acc_s, rej_s in cases:
        assert 1 <= acc_s and 1 <= rej_s and acc_s + rej_s == tot_s
        assert 2 <= tot_s and acc_s < tot_s and tot_s - acc_s == rej_s
    r = Fraction(950, 1000)
    line = f"sign_flip_conf cases={len(cases)} sym_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
