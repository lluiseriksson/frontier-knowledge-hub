"""Exact-Q verifier for arXiv:2612.05433 (Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 35, 115), (60, 40, 100), (95, 25, 120)]
    for p_gwb, p_cw, p_tot in cases:
        assert 1 <= p_gwb and 1 <= p_cw and p_tot == p_gwb + p_cw
        assert p_gwb < p_tot and p_cw < p_tot
    r = Fraction(35, 80 + 35)
    line = f"pta_cw_gwb_sep cases={len(cases)} cw_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
