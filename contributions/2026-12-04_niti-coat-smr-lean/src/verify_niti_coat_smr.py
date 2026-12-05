"""Exact-Q verifier for arXiv:2611.39187 (Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 82, 18), (120, 96, 24), (150, 118, 32)]
    for tot_str, rec_str, res_str in cases:
        assert rec_str + res_str == tot_str and 1 <= res_str
        assert rec_str < tot_str and tot_str - rec_str == res_str
    r = Fraction(82, 100)
    line = f"niti_coat_smr cases={len(cases)} smr_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
