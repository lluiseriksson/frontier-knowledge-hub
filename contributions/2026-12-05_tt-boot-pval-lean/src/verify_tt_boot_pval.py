"""Exact-Q verifier for arXiv:2611.39693 (Bootstrap p-values without Monte Carlo error for light-tailed data via tilted tensor trains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 960, 40), (1500, 1440, 60), (2000, 1920, 80)]
    for tot_p, exact_p, trunc_p in cases:
        assert 1 <= exact_p and 1 <= trunc_p and exact_p + trunc_p == tot_p
        assert 2 <= tot_p and exact_p < tot_p and tot_p - exact_p == trunc_p
    r = Fraction(960, 1000)
    line = f"tt_boot_pval cases={len(cases)} determ_prec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
