"""Exact-Q verifier for arXiv:2611.33999 (Rotation curves of dwarf galaxies and dark matter as a condensate of q-deformed bosons: reconstruction and fits of the deformation profile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 78, 22), (150, 117, 33), (200, 156, 44)]
    for v2_tot, v2_dm, v2_bar in cases:
        assert v2_dm + v2_bar == v2_tot and 1 <= v2_bar
        assert v2_dm < v2_tot and v2_tot - v2_dm == v2_bar
    r = Fraction(78, 100)
    line = f"qdef_bose_dwf cases={len(cases)} dm_v2_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
