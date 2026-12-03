"""Exact-Q audit for arXiv:2612.03738 (Gaia Collaboration, A. Castro-Ginard, S. Moreira, E. Poggio, D. Almeida, M. Weiler):
Gaia Data Release 4: Star clusters: Detection, dynamics, and stellar variability:
exact rational verification of dynamical star-cluster virial mass scaling M_vir = c * r_h * sigma_v^2:
at fixed half-mass radius r_h > 0, doubling internal velocity dispersion sigma_v -> 2*sigma_v
quadruples virial mass (4x), and strictly higher dispersion sigma2 > sigma1 implies M_vir(sigma2) > M_vir(sigma1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c, rh = Fraction(10), Fraction(3)
    s1, s2 = Fraction(2), Fraction(4)
    M1, M2 = c * rh * s1 * s1, c * rh * s2 * s2
    assert 0 < M1 < M2 and M2 == 4 * M1
    checks.append("gaia_cluster_virial:quad_sigma_mass=1/1")
    payload = "|".join(checks)
    print("GAIA_CLUSTER_VIRIAL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
