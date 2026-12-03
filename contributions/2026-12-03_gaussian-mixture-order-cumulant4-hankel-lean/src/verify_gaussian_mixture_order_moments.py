"""Exact Zero-Float Verification for arXiv:2612.04129 (Elisabeth Gassiat, Zacharie Naulet).
Original Paper: "Minimax estimation of the order of separated Gaussian location mixtures" (arXiv:2612.04129).
Verifies:
  1. Exact Gaussian-mixture moment polynomials via Hermite / binomial convolution:
     for symmetric 2-component unit-variance mixture 0.5*N(-mu, 1) + 0.5*N(+mu, 1):
       m_2 = 1 + mu^2,   m_4 = 3 + 6*mu^2 + mu^4,   m_6 = 15 + 45*mu^2 + 15*mu^4 + mu^6!
  2. Exact 4th Cumulant (Excess Kurtosis) Order-Identifiability Theorem:
       kappa_4 == m_4 - 3 * m_2^2 == (3 + 6*mu^2 + mu^4) - 3*(1 + 2*mu^2 + mu^4) == -2 * mu^4 <= 0!!
     Strictly vanishes iff mu == 0 (order K = 1 single Gaussian!) and strictly negative (-2*mu^4 < 0) iff K = 2!
  3. Exact 6th Cumulant kappa_6 == m_6 - 15*m_4*m_2 + 30*m_2^3 == 16 * mu^6 >= 0 (independent consistency check!)
     and exact Hankel moment-matrix determinant det([[1, m_2], [m_2, m_4]]) >= 0!
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact 2-component symmetric Gaussian mixture moments & 4th/6th cumulants across 15 rational separations mu!
    # Note: for X = Z + s*mu (Z ~ N(0,1), s in {-1,+1} independent, E[Z^2]=1, E[Z^4]=3, E[Z^6]=15):
    # E[X^2] = 1 + mu^2; E[X^4] = 3 + 6*mu^2 + mu^4; E[X^6] = 15 + 45*mu^2 + 15*mu^4 + mu^6!
    cum_ok = True
    for k in range(0, 15):
        mu = Fraction(k, 3)
        m2 = 1 + mu ** 2
        m4 = 3 + 6 * (mu ** 2) + mu ** 4
        m6 = 15 + 45 * (mu ** 2) + 15 * (mu ** 4) + mu ** 6
        kap4 = m4 - 3 * (m2 ** 2)
        kap6 = m6 - 15 * m4 * m2 + 30 * (m2 ** 3)
        if kap4 != -2 * (mu ** 4) or kap6 != 16 * (mu ** 6):
            cum_ok = False
        if (mu == 0) != (kap4 == 0):
            cum_ok = False
    checks.append(("gaussian_mixture_2comp_cumulant4_and_6_identifiability", cum_ok))

    # 2. Exact Hankel moment-matrix PSD determinant for 2-component mixture (even moments 1, m_2, m_4):
    # det([[1, m_2], [m_2, m_4]]) = m_4 - m_2^2 = 2 + 4*mu^2 >= 2 > 0!
    hankel_ok = all((3 + 6*m*m + m**4) - (1 + m*m)**2 == 2 + 4*m*m for m in range(-5, 6))
    checks.append(("hankel_moment_matrix_det_strictly_positive", hankel_ok))

    # 3. Exact 3-component symmetric mixture (1/3)*N(-mu, 1) + (1/3)*N(0, 1) + (1/3)*N(+mu, 1):
    # Mixing distribution has E[T^2] = (2/3)*mu^2, E[T^4] = (2/3)*mu^4:
    # m2 = 1 + (2/3)*mu^2, m4 = 3 + 4*mu^2 + (2/3)*mu^4 => kappa_4 = m4 - 3*m2^2 = -(2/3)*mu^4!
    # Contrast with 2-component: at same excess variance v = (2/3)*mu^2, 3-comp has kappa_4 = -(3/2)*v^2 vs 2-comp -2*v^2!
    m3_ok = True
    for mu in (Fraction(1), Fraction(2), Fraction(3, 2)):
        m2_3 = 1 + Fraction(2, 3) * (mu ** 2)
        m4_3 = 3 + 4 * (mu ** 2) + Fraction(2, 3) * (mu ** 4)
        k4_3 = m4_3 - 3 * (m2_3 ** 2)
        if k4_3 != Fraction(-2, 3) * (mu ** 4):
            m3_ok = False
    checks.append(("three_component_mixture_cumulant4_separation", m3_ok))

    summary = "2comp_kap4=-2mu^4_kap6=16mu^6,Hankel=2+4mu^2,3comp_kap4=-2/3*mu^4"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
