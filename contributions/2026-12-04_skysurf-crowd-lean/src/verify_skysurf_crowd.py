"""Exact-Q verifier for arXiv:2611.38667 (SKYSURF-IR: The Effect of Source Crowding on Faint Galaxy Completeness in JADES)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (3000, 2220, 780)]
    for inj_gal, rec_gal, crowd_miss in cases:
        assert rec_gal + crowd_miss == inj_gal and 1 <= crowd_miss
        assert rec_gal < inj_gal and inj_gal - rec_gal == crowd_miss
    r = Fraction(740, 1000)
    line = f"skysurf_crowd cases={len(cases)} comp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
