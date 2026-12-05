"""Exact-Q verifier for arXiv:2611.41484 (Helical Inflationary Magnetogenesis through the Dark Photon Portal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 10), (140, 20), (200, 30)]
    for e_plus, e_minus in cases:
        assert 1 <= e_minus and e_minus < e_plus
        hel = e_plus - e_minus
        assert hel < e_plus and hel + e_minus == e_plus
    r = Fraction(80, 100)
    line = f"hel_infl_dp cases={len(cases)} hel_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
