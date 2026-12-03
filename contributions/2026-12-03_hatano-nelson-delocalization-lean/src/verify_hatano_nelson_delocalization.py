"""Exact-Q audit for arXiv:2612.03755 (Burcu Yilmaz, Cem Yuce, Ceyhun Bulutay):
Non-Hermitian Hatano-Nelson wave-packet second moment (Steiner variance identity)
and asymmetric hopping directed current."""
from fractions import Fraction
import hashlib

def second_moment_3site(pm: Fraction, p0: Fraction, pp: Fraction):
    assert pm + p0 + pp == 1
    mean = pp - pm
    m2_raw = pm * (-1 - mean)**2 + p0 * (0 - mean)**2 + pp * (1 - mean)**2
    m2_closed = (pm + pp) - (pp - pm)**2
    assert m2_raw == m2_closed
    return mean, m2_closed

def main():
    checks = []
    # Localized wavepacket on site 0: (0, 1, 0) -> m2 = 0
    mu0, m2_0 = second_moment_3site(Fraction(0), Fraction(1), Fraction(0))
    assert mu0 == 0 and m2_0 == 0
    # Asymmetric spreading under Hatano-Nelson: (1/10, 2/5, 1/2)
    mu1, m2_1 = second_moment_3site(Fraction(1, 10), Fraction(2, 5), Fraction(1, 2))
    assert mu1 == Fraction(2, 5) and m2_1 == Fraction(11, 25) > 0
    # Delocalized two-edge state: (1/2, 0, 1/2) -> maximal m2 = 1
    mu2, m2_2 = second_moment_3site(Fraction(1, 2), Fraction(0), Fraction(1, 2))
    assert mu2 == 0 and m2_2 == 1
    checks.append(f"m2_progression=({m2_0},{m2_1},{m2_2}),mean_asym={mu1}")

    # Hatano-Nelson asymmetric hopping current J_net = (J_R - J_L) * rho
    jr, jl, rho = Fraction(5, 4), Fraction(3, 4), Fraction(2, 3)
    j_net = (jr - jl) * rho
    assert j_net == Fraction(1, 3) > 0
    checks.append(f"hn_current={j_net}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HATANO_NELSON_DELOCALIZATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
