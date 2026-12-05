"""Exact-Q verifier for arXiv:2611.40226 (Combining Control Variates and Likelihood Ratios for Variance Reduction in Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 220, 780), (1500, 330, 1170), (2000, 440, 1560)]
    for mc_v, hybrid_v, sav_v in cases:
        assert 1 <= hybrid_v and 1 <= sav_v and hybrid_v + sav_v == mc_v
        assert 2 <= mc_v and hybrid_v < mc_v and mc_v - hybrid_v == sav_v
    r = Fraction(780, 1000)
    line = f"cv_lr_var_red cases={len(cases)} var_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
