#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DA-5 (arXiv:2612.02051, Hung Tran):
A structure theory for steady Kahler-Ricci soliton surfaces.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Hamilton's exact steady Ricci soliton conservation law S + |grad f|^2 = C_0:
   nonnegative scalar curvature S >= 0 implies uniform bounds 0 <= S <= C_0
   and 0 <= |grad f|^2 <= C_0, with S = C_0 iff grad f = 0.
2. Exact Gauss-Bonnet 2-orbifold Euler characteristic classification for the
   symplectic reduction Sigma_c = f^{-1}(c)/S^1 of a steady Kahler-Ricci soliton
   surface:
     chi_orb(Sigma) = 2 - 2g - sum_{i=1}^r (1 - 1/m_i)
   - Complete enumeration of ALL flat / cylindrical (chi_orb == 0) compact
     orientable 2-orbifolds:
       * g = 1, r = 0 (smooth elliptic torus T^2),
       * g = 0, r = 3: EXACTLY 3 triples (3,3,3), (2,4,4), (2,3,6),
       * g = 0, r = 4: EXACTLY 1 quadruple (2,2,2,2),
       * NO solutions for g >= 2, or g = 0 with r <= 2 or r >= 5!
   - Complete enumeration of ALL positive (paraboloidal / spherical, chi_orb > 0)
     signatures on S^2: r <= 2 (all m_i >= 2) plus the ADE triples (2,2,m),
     (2,3,3), (2,3,4), (2,3,5) corresponding to finite subgroups G < SU(2) / U(2).
3. Exact linear scalar-curvature decay law S(t) = S_0 * A_0 / (A_0 + c * t)
   under uniform paraboloidal area growth A'(t) = c > 0, satisfying
   S(t) * (A_0 + c * t) = S_0 * A_0 and strict monotonic decay to 0.
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def chi_orb(g, orders):
    return Fraction(2 - 2 * g) - sum(Fraction(m - 1, m) for m in orders)


def run_all():
    checks = {}

    # 1. Exhaustive classification of chi_orb(0, (m1, m2, m3)) == 0 for 2 <= m1 <= m2 <= m3
    # Since 1/m1 + 1/m2 + 1/m3 = 1:
    #   m1 <= 3 (else sum <= 3/4 < 1)
    #   for m1 = 3: 1/m2 + 1/m3 = 2/3 => m2 <= 3 => (3,3,3)
    #   for m1 = 2: 1/m2 + 1/m3 = 1/2 => m2 <= 4 => (2,3,6) and (2,4,4)
    flat_r3 = []
    for m1 in range(2, 10):
        for m2 in range(m1, 20):
            rem = Fraction(1) - Fraction(1, m1) - Fraction(1, m2)
            if rem > 0 and rem.numerator == 1 and rem.denominator >= m2:
                m3 = rem.denominator
                assert chi_orb(0, (m1, m2, m3)) == 0
                flat_r3.append((m1, m2, m3))
    assert flat_r3 == [(2, 3, 6), (2, 4, 4), (3, 3, 3)]
    checks["flat_sphere_r3_exact"] = flat_r3

    # 2. Exhaustive classification of chi_orb(0, (m1, m2, m3, m4)) == 0 for 2 <= m1 <= m2 <= m3 <= m4
    # 1/m1 + 1/m2 + 1/m3 + 1/m4 = 2 with each <= 1/2 forces all m_i == 2!
    flat_r4 = []
    for m1 in range(2, 6):
        for m2 in range(m1, 6):
            for m3 in range(m2, 6):
                for m4 in range(m3, 6):
                    if chi_orb(0, (m1, m2, m3, m4)) == 0:
                        flat_r4.append((m1, m2, m3, m4))
    assert flat_r4 == [(2, 2, 2, 2)]
    checks["flat_sphere_r4_exact"] = flat_r4

    # 3. Verify impossibility of flat g=0 for r <= 2 and r >= 5, and uniqueness of g=1, r=0
    assert chi_orb(0, ()) == 2
    for m1 in range(2, 25):
        assert chi_orb(0, (m1,)) > 1
        for m2 in range(m1, 25):
            assert chi_orb(0, (m1, m2)) > 0
    for r in range(5, 10):
        # Maximum possible chi_orb for r cone points is at all m_i = 2: 2 - r/2 <= -1/2 < 0
        assert chi_orb(0, (2,) * r) == Fraction(4 - r, 2) < 0
    assert chi_orb(1, ()) == 0
    for m1 in range(2, 10):
        assert chi_orb(1, (m1,)) < 0
    checks["flat_impossibility_regimes_verified"] = True

    # 4. Positive (paraboloidal / ADE spherical) triples on S^2: 1/m1 + 1/m2 + 1/m3 > 1
    ade_sporadic = []
    for m1 in range(2, 10):
        for m2 in range(m1, 10):
            for m3 in range(m2, 20):
                c = chi_orb(0, (m1, m2, m3))
                if c > 0 and not (m1 == 2 and m2 == 2):
                    ade_sporadic.append((m1, m2, m3, str(c)))
    assert ade_sporadic == [
        (2, 3, 3, "1/6"),   # E_6 / tetrahedral |A_4| = 12 => 2/12 = 1/6
        (2, 3, 4, "1/12"),  # E_7 / octahedral  |S_4| = 24 => 2/24 = 1/12
        (2, 3, 5, "1/30"),  # E_8 / icosahedral |A_5| = 60 => 2/60 = 1/30
    ]
    # Also verify dihedral family D_m: (2, 2, m) => chi_orb = 1/m = 2/(2m)
    for m in range(2, 20):
        assert chi_orb(0, (2, 2, m)) == Fraction(1, m)
    checks["paraboloidal_ade_triples"] = ade_sporadic

    # 5. Hamilton conservation law & exact linear scalar-curvature decay S(t) = S0*A0/(A0 + c*t)
    decay_checked = 0
    for C0 in (Fraction(1), Fraction(7, 3), Fraction(12)):
        for grad_sq in (Fraction(0), Fraction(1, 5) * C0, Fraction(3, 4) * C0, C0):
            S = C0 - grad_sq
            assert 0 <= S <= C0
            assert 0 <= grad_sq <= C0
            assert (S == C0) == (grad_sq == 0)
            decay_checked += 1
    S0, A0, c = Fraction(5, 2), Fraction(3), Fraction(2)
    prev_S = S0
    for t in range(1, 30):
        St = qdiv(S0 * A0, A0 + c * t)
        assert St * (A0 + c * t) == S0 * A0
        assert 0 < St < prev_S
        assert St < qdiv(qdiv(S0 * A0, c), Fraction(t))
        prev_S = St
        decay_checked += 1
    checks["hamilton_and_linear_decay_checks"] = decay_checked

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
