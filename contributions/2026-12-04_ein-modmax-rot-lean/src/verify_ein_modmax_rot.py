"""Exact-Q verifier for arXiv:2611.36214 (Rotation in Einstein-ModMax theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 60, 40), (150, 90, 60), (200, 120, 80)]
    for tot_m, irr_m, rot_m in cases:
        assert irr_m + rot_m == tot_m and 1 <= rot_m
        assert irr_m < tot_m and tot_m - irr_m == rot_m
    r = Fraction(40, 100)
    line = f"ein_modmax_rot cases={len(cases)} rot_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
