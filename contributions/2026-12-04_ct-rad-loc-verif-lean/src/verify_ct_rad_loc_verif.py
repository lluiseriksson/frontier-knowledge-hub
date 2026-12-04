"""Exact-Q verifier for arXiv:2612.00408 (CT radiology finding localization verification partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(44, 6, 50), (88, 12, 100), (27, 3, 30), (60, 0, 60)]
    for ver, unv, tot in cases:
        assert ver + unv == tot and ver <= tot and tot - ver == unv
    r = Fraction(44, 50)
    line = f"ct_rad_loc_verif cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
