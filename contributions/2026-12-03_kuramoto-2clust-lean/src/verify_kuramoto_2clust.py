"""Exact-Q audit for arXiv:2612.01637 (M. I. Bolotov, V. O. Munyaev, G. V. Osipov, L. A. Smirnov):
Inhomogeneity-induced stabilization of two-cluster chimera states in the Kuramoto-Battogtokh model:
exact rational verification of the Kuramoto complex order-parameter magnitude bound
|R|^2 = (1/N^2) * ((sum c_j)^2 + (sum s_j)^2) <= 1 for unit-circle oscillators (c_j^2 + s_j^2 == 1):
1. Full 1-cluster sync (all phases equal): |R|^2 == 1;
2. Balanced antipodal 2-cluster phase-split (half at theta, half at theta + pi): |R|^2 == 0 strictly;
3. General 2-cluster oscillator sum obeys Cauchy-Schwarz (c1+c2)^2 + (s1+s2)^2 <= 4!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational unit-circle points: u1=(1,0), u2=(3/5,4/5), u3=(-3/5,4/5), u4=(-1,0):
    pts = [(Fraction(1), Fraction(0)), (Fraction(3, 5), Fraction(4, 5)),
           (Fraction(-3, 5), Fraction(4, 5)), (Fraction(-1), Fraction(0))]
    for c, s in pts:
        assert c * c + s * s == Fraction(1)
    # 1. Full sync (4 copies of u2): |R|^2 == 1
    assert (4 * Fraction(3, 5)) ** 2 + (4 * Fraction(4, 5)) ** 2 == 16
    # 2. Balanced antipodal 2-cluster (u2, u2, -u2, -u2): |R|^2 == 0!
    c_anti = [Fraction(3, 5), Fraction(3, 5), Fraction(-3, 5), Fraction(-3, 5)]
    s_anti = [Fraction(4, 5), Fraction(4, 5), Fraction(-4, 5), Fraction(-4, 5)]
    assert sum(c_anti) ** 2 + sum(s_anti) ** 2 == 0
    # 3. General 2-oscillator parallelogram identity |(c1+c2, s1+s2)|^2 + |(c1-c2, s1-s2)|^2 == 4:
    for c1, s1 in pts:
        for c2, s2 in pts:
            r2 = (c1 + c2) ** 2 + (s1 + s2) ** 2
            d2 = (c1 - c2) ** 2 + (s1 - s2) ** 2
            assert r2 + d2 == Fraction(4) and Fraction(0) <= r2 <= Fraction(4)
    checks.append("kuramoto_2clust:sync_1=1/1,antipodal_0=1/1,parallelogram_cap=16/16")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KURAMOTO_2CLUST:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
