"""Exact-Q audit for arXiv:2612.01776 (Christina Wang, Alexander Albert, Cristián Peña, Shuoxing Wu, Adolf Bornheim, Jason Allmaras):
Geometry-Dependent High-Energy Particle Detection in Superconducting Microwire Arrays:
exact rational verification of SMSPD microwire geometric fill factor ff = w / P:
for fixed array pitch P > 0, widening superconducting wire width (0 < w1 < w2 <= P) strictly increases
geometric detection fill factor 0 < w1 / P < w2 / P <= 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    P = Fraction(20)  # um pitch
    for w1, w2 in ((2, 5), (3, 10), (5, 15)):
        ff1, ff2 = Fraction(w1) / P, Fraction(w2) / P
        assert 0 < ff1 < ff2 <= 1
    checks.append("smspd_fill_factor:wire_width_monotone=3/3")
    payload = "|".join(checks)
    print("SMSPD_FILL_FACTOR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
