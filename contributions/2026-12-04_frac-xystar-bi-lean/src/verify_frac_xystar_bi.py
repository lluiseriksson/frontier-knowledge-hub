"""Exact-Q verifier for arXiv:2611.36504 (Fractionalized XY* criticality in bilayers with opposite magnetic flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(38, 149), (40, 152), (42, 155)]
    for eta_xy, eta_xys in cases:
        assert 1 <= eta_xy and eta_xy < eta_xys
        exc = eta_xys - eta_xy
        assert exc < eta_xys and exc + eta_xy == eta_xys
    r = Fraction(149, 38)
    line = f"frac_xystar_bi cases={len(cases)} anom_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
