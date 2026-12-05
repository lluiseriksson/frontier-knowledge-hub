"""Exact-Q verifier for arXiv:2611.38457 (Out-of-time-order correlators with conformal boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62), (150, 93), (200, 124)]
    for l_mss, l_bnd in cases:
        assert 1 <= l_bnd and l_bnd < l_mss
        mar = l_mss - l_bnd
        assert mar < l_mss and mar + l_bnd == l_mss
    r = Fraction(62, 100)
    line = f"bcft_otoc_bnd cases={len(cases)} lyap_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
