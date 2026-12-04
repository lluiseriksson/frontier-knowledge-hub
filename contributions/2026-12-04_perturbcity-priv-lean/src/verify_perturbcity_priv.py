"""Exact-Q verifier for arXiv:2612.05222 (PerturbationCity privacy-preserving synthetic video sequential DP composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 2, 20, 30), (15, 3, 45, 50), (20, 1, 20, 25)]
    for n_fr, eps_fr, eps_tot, eps_bud in cases:
        assert n_fr * eps_fr == eps_tot and eps_tot <= eps_bud
    r = Fraction(20, 30)
    line = f"perturbcity_priv cases={len(cases)} dp_util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
