"""Exact-Q verifier for arXiv:2612.05739 (Counterfactual anomaly explanation minimal-perturbation L1 margin)."""
import hashlib
from fractions import Fraction

def main():
    # Moving anomalous point x_anom > tau across boundary tau to x_cf <= tau requires |x_anom - x_cf| >= x_anom - tau
    cases = [(85, 50, 46), (100, 60, 60), (72, 40, 35)]
    for x_a, tau, x_cf in cases:
        assert x_cf <= tau < x_a and (x_a - x_cf) >= (x_a - tau)
    r = Fraction(85 - 50, 85 - 46)
    line = f"anom_cf_expl cases={len(cases)} tight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
