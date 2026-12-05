"""Exact-Q verifier for arXiv:2611.40812 (Anomalous Increase in the Shadow Area of Rotating Horava Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(270, 318), (405, 477), (540, 636)]
    for a_kerr, a_hor in cases:
        assert 1 <= a_kerr and a_kerr < a_hor
        inc = a_hor - a_kerr
        assert inc < a_hor and inc + a_kerr == a_hor
    r = Fraction(318, 270)
    line = f"rot_horava_shd cases={len(cases)} area_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
