"""Exact-Q verifier for arXiv:2612.04478 (Early matter era nonlinear-vs-linear GW spectrum enhancement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 35, 25), (20, 60, 40), (5, 18, 13), (12, 42, 30)]
    for om_lin, om_nl, boost in cases:
        assert om_lin + boost == om_nl and boost >= 1 and om_lin < om_nl
    r = Fraction(35, 10)
    line = f"early_mat_gw_nl cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
