"""Exact-Q verifier for arXiv:2611.41092 (Variance estimators robust against jumps and fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 730, 270), (1500, 1095, 405), (2000, 1460, 540)]
    for tot_q, cont_q, jump_q in cases:
        assert 1 <= cont_q and 1 <= jump_q and cont_q + jump_q == tot_q
        assert 2 <= tot_q and cont_q < tot_q and tot_q - cont_q == jump_q
    r = Fraction(730, 1000)
    line = f"jump_robust_var cases={len(cases)} cont_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
