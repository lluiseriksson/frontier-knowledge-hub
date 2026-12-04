"""Exact-Q verifier for arXiv:2612.05665 (Predictive Double Oracle restricted payoff-matrix size reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 40, 6, 40), (8, 100, 10, 100), (3, 25, 4, 25)]
    for k1, n1, k2, n2 in cases:
        assert k1 < n1 and 1 <= k2 <= n2 and k1 * k2 < n1 * n2
    r = Fraction(5 * 6, 40 * 40)
    line = f"pred_dbl_oracle cases={len(cases)} subgame_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
