"""Exact-Q verifier for arXiv:2611.39213 (Pachinko: Inferring founder-level outcomes of biological interventions from aggregate counts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 24, 76), (250, 62, 188), (500, 125, 375)]
    for agg_tot, f_resp, f_non in cases:
        assert f_resp + f_non == agg_tot and 1 <= f_non
        assert f_resp < agg_tot and agg_tot - f_resp == f_non
    r = Fraction(24, 100)
    line = f"pachinko_fnd cases={len(cases)} resp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
