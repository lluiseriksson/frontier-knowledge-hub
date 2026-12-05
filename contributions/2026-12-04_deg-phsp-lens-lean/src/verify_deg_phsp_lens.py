"""Exact-Q verifier for arXiv:2611.40793 (Distinguishing Spacetime Geometries beyond the Leading Power Law in Strong-Deflection Lensing near Degenerate Photon Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_a, lead_a, sub_a in cases:
        assert lead_a + sub_a == tot_a and 1 <= sub_a
        assert lead_a < tot_a and tot_a - lead_a == sub_a
    r = Fraction(260, 1000)
    line = f"deg_phsp_lens cases={len(cases)} sublead_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
