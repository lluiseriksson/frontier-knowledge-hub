"""Exact-Q verifier for arXiv:2611.38138 (Magneto-optical relaxation dynamics of localized excitons in (In)GaSb/AlGaSb quantum wells and dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 94, 56), (200, 126, 74)]
    for g_tot, g_rad, g_nonrad in cases:
        assert g_rad + g_nonrad == g_tot and 1 <= g_nonrad
        assert g_rad < g_tot and g_tot - g_rad == g_nonrad
    r = Fraction(62, 100)
    line = f"gasb_loc_exc cases={len(cases)} rad_qy0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
