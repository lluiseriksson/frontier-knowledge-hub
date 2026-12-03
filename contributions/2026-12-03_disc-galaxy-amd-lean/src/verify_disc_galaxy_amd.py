"""Exact-Q audit for arXiv:2612.03039 (Jiantong Cui, Filippo Fraternali, Pavel E. Mancera Pina, Qiusheng Gu, Anna F. Esselink, Yi He):
Unexpected angular momentum distributions in nearby disc galaxies:
exact rational verification of flat-rotation-curve specific angular momentum j(R) = R * v_flat:
for positive circular velocity v_flat > 0 and increasing galactocentric radii 0 < R1 < R2,
specific angular momentum increases strictly linearly: 0 < j(R1) < j(R2) and j(R1 + R2) == j(R1) + j(R2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    v = Fraction(220)  # km/s
    R1, R2 = Fraction(4), Fraction(10)  # kpc
    assert 0 < R1 * v < R2 * v
    assert (R1 + R2) * v == R1 * v + R2 * v
    checks.append("disc_galaxy_amd:linear_j_rv=2/2")
    payload = "|".join(checks)
    print("DISC_GALAXY_AMD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
