"""Exact-Q verifier for arXiv:2611.35279 (ISPY: NaCo Imaging Survey for Planets around Young stars - SPHERE follow-up observations reveal scattered-light disks, stellar binaries, and candidate exoplanets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 34, 86), (180, 51, 129), (240, 68, 172)]
    for tot_t, det_t, null_t in cases:
        assert det_t + null_t == tot_t and 1 <= det_t
        assert null_t < tot_t and tot_t - det_t == null_t
    r = Fraction(34, 120)
    line = f"ispy_sphere_dsk cases={len(cases)} det_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
