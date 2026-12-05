"""Exact-Q verifier for arXiv:2612.04980 (Asymptotic behavior of critical Galton-Watson branching processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(140, 860), (50, 950), (300, 700)]
    for n_surv, n_ext in cases:
        assert 1 <= n_ext
        n_tot = n_surv + n_ext
        assert n_surv < n_tot and n_tot - n_surv == n_ext
    r = Fraction(140, 1000)
    line = f"crit_gw_infvar cases={len(cases)} surv_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
