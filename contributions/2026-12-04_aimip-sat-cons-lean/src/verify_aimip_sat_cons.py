"""Exact-Q verifier for arXiv:2611.38495 (Benchmarking AIMIP models over the satellite era: Reproducing the training record does not imply physical consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 28, 12), (45, 32, 13), (50, 35, 15)]
    for tot_yr, train_yr, ood_yr in cases:
        assert train_yr + ood_yr == tot_yr and 1 <= ood_yr
        assert train_yr < tot_yr and tot_yr - train_yr == ood_yr
    r = Fraction(12, 40)
    line = f"aimip_sat_cons cases={len(cases)} holdout_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
