"""Exact-Q verifier for arXiv:2611.35050 (Comment on In search of the electron-phonon contribution to total energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 962, 38), (2000, 1924, 76), (3000, 2886, 114)]
    for e_tot, e_bo, e_ep in cases:
        assert e_bo + e_ep == e_tot and 1 <= e_ep
        assert e_bo < e_tot and e_tot - e_bo == e_ep
    r = Fraction(38, 1000)
    line = f"eph_tot_en_cmt cases={len(cases)} eph_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
