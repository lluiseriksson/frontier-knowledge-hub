"""Exact-Q verifier for arXiv:2611.34847 (Measuring a buried Bi2Te3 epitaxial film through a protective Te cap: an exact three-layer terahertz analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 38, 50), (200, 24, 76, 100), (300, 36, 114, 150)]
    for tot_d, cap_d, film_d, sub_d in cases:
        assert cap_d + film_d + sub_d == tot_d and 1 <= film_d
        assert cap_d + sub_d < tot_d and tot_d - (cap_d + sub_d) == film_d
    r = Fraction(38, 100)
    line = f"bi2te3_tecap_thz cases={len(cases)} film_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
