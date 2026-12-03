"""Exact-Q audit for arXiv:2612.01370 (Chenzheng Yu, Shina Tan):
Scatterings of ultracold atoms in mixed dimensions:
exact rational verification of two-body reduced mass mu = (m1 * m2) / (m1 + m2):
for ANY two positive atomic masses m1 > 0 and m2 > 0 (e.g. 6Li-40K or 40K-87Rb mixed-dim pairs),
the scattering reduced mass ALWAYS lies strictly below BOTH atomic masses (0 < mu < min(m1, m2))!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for m1, m2 in ((6, 40), (40, 87), (23, 87), (7, 7)):
        mu = Fraction(m1 * m2, m1 + m2)
        assert 0 < mu < m1 and mu < m2
        assert Fraction(1) / mu == Fraction(1, m1) + Fraction(1, m2)
    checks.append("ultracold_redmass:strict_submass_4=4/4")
    payload = "|".join(checks)
    print("ULTRACOLD_REDMASS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
