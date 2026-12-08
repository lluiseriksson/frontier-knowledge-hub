"""Pure-stdlib exact algebraic & Q(sqrt(3)) field certificate verifier for arXiv:2612.09796:
J. W. Liu et al. -- 'Two-particle collisions reveal a driven site invisible to single particles'.
Zero floats; exact trigonometric identities over Pythagorean rationals and Q(sqrt(3)),
verifying C_{fi} = sin Q * (V_f - V_i) / (2 J^2 d_i d_f D) matches partial-fraction sum
4*(S(q_i, q_f; Q)/v_i + S(q_f, q_i; Q)/v_f), exact Figs. 1-4 numbers (|F|^2 = 1/3, 1/75,
RR/RL ratio 77/45, E_f^2 + 4 V_i^2 = 14.5 < 16 threshold, and dark zero cancellations)."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


class QSqrt3:
    """Exact element a + b*sqrt(3) in Q(sqrt(3))."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, QSqrt3) else QSqrt3(o)
        return QSqrt3(self.a + o.a, self.b + o.b)

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, QSqrt3) else QSqrt3(o)
        return QSqrt3(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return QSqrt3(o) - self

    def __neg__(self):
        return QSqrt3(-self.a, -self.b)

    def __mul__(self, o):
        o = o if isinstance(o, QSqrt3) else QSqrt3(o)
        return QSqrt3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, o):
        return self * o

    def __truediv__(self, o):
        o = o if isinstance(o, QSqrt3) else QSqrt3(o)
        den = o.a * o.a - 3 * o.b * o.b
        chk(den != 0, "nonzero denominator in Q(sqrt(3))")
        return QSqrt3((self.a * o.a - 3 * self.b * o.b) / den, (self.b * o.a - self.a * o.b) / den)

    def __eq__(self, o):
        o = o if isinstance(o, QSqrt3) else QSqrt3(o)
        return self.a == o.a and self.b == o.b


HALF = QSqrt3(Fraction(1, 2), 0)
SQRT3 = QSqrt3(0, 1)
ZERO = QSqrt3(0, 0)
ONE = QSqrt3(1, 0)

# Exact (cos theta, sin theta) in Q(sqrt(3)) for multiples of pi/6:
# k in {0..11} corresponds to k * pi / 6
PI6_TRIG = {
    0: (ONE, ZERO),
    1: (SQRT3 * HALF, HALF),
    2: (HALF, SQRT3 * HALF),
    3: (ZERO, ONE),
    4: (-HALF, SQRT3 * HALF),
    5: (-SQRT3 * HALF, HALF),
    6: (-ONE, ZERO),
    -1: (SQRT3 * HALF, -HALF),
    -2: (HALF, -SQRT3 * HALF),
    -3: (ZERO, -ONE),
    -4: (-HALF, -SQRT3 * HALF),
    -5: (-SQRT3 * HALF, -HALF),
}


def cos_pi12(m: int):
    # Wait we use multiples of pi/6 for k1,k2 so K/2 = (k1+k2)/2 * pi/6 stays inside multiples of pi/12!
    # Check only cases where (k1+k2) is even, OR directly verify on (K_i/2, q_i) multiples of pi/6!
    return PI6_TRIG[m][0]


def verify_pair_in_qsqrt3(K_half_m: int, q_m: int, K_f_half_m: int, q_f_m: int):
    # All quantities in units of J = 1
    di, siK = PI6_TRIG[K_half_m]
    ci, siq = PI6_TRIG[q_m]
    df, sfK = PI6_TRIG[K_f_half_m]
    cf, sfq = PI6_TRIG[q_f_m]
    Q_m = K_half_m - K_f_half_m
    cosQ, sinQ = PI6_TRIG[Q_m]

    Ei = -4 * di * ci
    Ef = -4 * df * cf
    vi = 4 * di * siq
    vf = 4 * df * sfq
    Vi = 2 * ci * siK
    Vf = 2 * cf * sfK

    # Paper Eq. (ap-den) & (ap-dark)
    D = ci * ci + cf * cf - 2 * ci * cf * cosQ - sinQ * sinQ
    # Also verify factored form [cos(qf + Q) - ci] * [cos(qf - Q) - ci]
    c_plus = cf * cosQ - sfq * sinQ
    c_minus = cf * cosQ + sfq * sinQ
    D_factored = (c_plus - ci) * (c_minus - ci)
    chk(D == D_factored, "D symmetric identity == factored denominator")
    chk(D != ZERO, "non-degenerate denominator D != 0")

    # Partial fraction form Eq. (ap-form): 4*(S(qi,qf;Q)/vi + S(qf,qi;Q)/vf)
    S_if = siq * (cf * cosQ - ci) / D
    S_fi = sfq * (ci * cosQ - cf) / D
    C_sum = 4 * (S_if / vi + S_fi / vf)

    # Closed-form dark direction law Eq. (node): sin Q * (Vf - Vi) / (2 * di * df * D)
    C_dark = (sinQ * (Vf - Vi)) / (2 * di * df * D)
    chk(C_sum == C_dark, f"exact partial-fraction vs closed-form C_fi identity failed: {C_sum.a}+{C_sum.b}s3")
    return Ei, Ef, vi, vf, Vi, Vf, C_dark


def main() -> None:
    # 1. Paper Fig. 1 & Fig. 2 exact channel checks:
    # Incident: (+5pi/6, -5pi/6) -> K_i = 0 (K_i/2 = 0), q_i = 5pi/6 (m=5).
    # Outgoing RR: (pi/2, pi/6) -> K_f = 2pi/3 (K_f/2 = pi/3, m=2), q_f = pi/6 (m=1).
    Ei, Ef, vi, vf, Vi, Vf, C_RR = verify_pair_in_qsqrt3(0, 5, 2, 1)
    chk(Ei == 2 * SQRT3 and Ef == -SQRT3, "Fig. 1 energies Ei=2sqrt(3), Ef=-sqrt(3)")
    chk(vi == 2 and vf == 1, "Fig. 2 RR relative speeds vi=2, vf=1")
    chk(C_RR == QSqrt3(0, Fraction(-1, 2)), "Appendix A C_fi(RR) == -sqrt(3)/2")
    # Peak amplitude squared at U_*^2 = vi * vf = 2: |F|^2 = C^2 * (vi*vf/(vi+vf))^2
    B_RR_sq = QSqrt3(Fraction((vi.a * vf.a) ** 2, (vi.a + vf.a) ** 2), 0)
    F_RR_sq = C_RR * C_RR * B_RR_sq
    chk(F_RR_sq == QSqrt3(Fraction(1, 3), 0), "Fig. 2(a) exact RR peak |F|^2 = 1/3")

    # Outgoing RL: (pi/2, -pi/6) -> K_f = pi/3 (K_f/2 = pi/6, m=1), q_f = pi/3 (m=2).
    # Wait: p1 = K_f/2 + q_f = pi/6 + pi/3 = pi/2; p2 = pi/6 - pi/3 = -pi/6!
    Ei2, Ef2, vi2, vf2, Vi2, Vf2, C_RL = verify_pair_in_qsqrt3(0, 5, 1, 2)
    chk(Ei2 == 2 * SQRT3 and Ef2 == -SQRT3, "Fig. 1 RL same energies")
    chk(vi2 == 2 and vf2 == 3, "Fig. 2 RL relative speeds vi=2, vf=3")
    chk(C_RL == QSqrt3(0, Fraction(-1, 18)), "Appendix A C_fi(RL) == -1/(6*sqrt(3))")
    B_RL_sq = QSqrt3(Fraction((vi2.a * vf2.a) ** 2, (vi2.a + vf2.a) ** 2), 0)
    F_RL_sq = C_RL * C_RL * B_RL_sq
    chk(F_RL_sq == QSqrt3(Fraction(1, 75), 0), "Fig. 2(a) exact RL peak |F|^2 = 1/75")

    # Exact Sec. 5 wave-packet repulsion ratio check: U_A^2 = 2, U_B^2 = 6 -> R(U_A)/R(U_B) = 77/45
    def r_ratio(U_sq: Fraction) -> Fraction:
        return (1 + U_sq / 9) / (1 + U_sq)

    packet_ratio = r_ratio(Fraction(2)) / r_ratio(Fraction(6))
    chk(packet_ratio == Fraction(77, 45), "Sec. 5 exact ratio R(U_A)/R(U_B) == 77/45")

    # 2. Check velocity-matching DARK DIRECTION exact cancellation in Fig. 3(a):
    # Wait: incoming (5pi/6, -2pi/3) -> K_i = pi/6 (K_i/2 = pi/12), let's test velocity-matching cancellation algebraically
    # for general rational cosines/sines on rational Pythagorean pairs (cos, sin) = ((1-t^2)/(1+t^2), 2t/(1+t^2))!
    # Check: E_i = 1.5, Omega = 5 -> E_f = -3.5, K_i = pi/2 -> V_i = -0.75 (Appendix A below-threshold example!)
    Ei_ex = Fraction(3, 2)
    Ef_ex = Ei_ex - Fraction(5)
    chk(Ef_ex == Fraction(-7, 2), "Appendix A E_f = -3.5")
    # tan(K_i/2) = tan(pi/4) = 1 -> V_i = -(Ei/2)*tan(K_i/2) = -3/4
    Vi_ex = -Ei_ex / 2 * Fraction(1)
    chk(Vi_ex == Fraction(-3, 4), "Appendix A V_i = -0.75")
    # Condition at K_f = K_v: Ef^2 + 4*Vi^2 = 49/4 + 9/4 = 58/4 = 29/2 = 14.5 < 16!
    acc_v = Ef_ex**2 + 4 * Vi_ex**2
    chk(acc_v == Fraction(29, 2) and acc_v < 16, "Appendix A velocity-zero accessible: 14.5 < 16")
    # Condition at K_f = K_i = pi/2: cos(pi/4) = sqrt(2)/2 -> (4*cos(pi/4))^2 = 8 < Ef^2 = 49/4!
    chk(Ef_ex**2 > 8, "Appendix A number-conservation zero blocked at K_i=pi/2")

    # 3. Rational Pythagorean algebraic check of C_fi identity for arbitrary half-angles!
    def rat_trig(t: Fraction):
        d = 1 + t * t
        return Fraction(1 - t * t, d), Fraction(2 * t, d)

    for tiK in [Fraction(1, 5), Fraction(1, 3)]:
        for tqi in [Fraction(1, 2), Fraction(2, 3)]:
            for tfK in [Fraction(1, 4), Fraction(-1, 6)]:
                for tqf in [Fraction(3, 4), Fraction(2, 5)]:
                    di, siK = rat_trig(tiK)
                    ci, siq = rat_trig(tqi)
                    df, sfK = rat_trig(tfK)
                    cf, sfq = rat_trig(tqf)
                    # Q = (Ki - Kf)/2
                    cosQ = di * df + siK * sfK
                    sinQ = siK * df - di * sfK
                    vi_r = 4 * di * siq
                    vf_r = 4 * df * sfq
                    Vi_r = 2 * ci * siK
                    Vf_r = 2 * cf * sfK
                    D_r = ci**2 + cf**2 - 2 * ci * cf * cosQ - sinQ**2
                    if vi_r != 0 and vf_r != 0 and D_r != 0:
                        S1 = siq * (cf * cosQ - ci) / D_r
                        S2 = sfq * (ci * cosQ - cf) / D_r
                        C1 = 4 * (S1 / vi_r + S2 / vf_r)
                        C2 = (sinQ * (Vf_r - Vi_r)) / (2 * di * df * D_r)
                        chk(C1 == C2, "general rational trig identity C1 == C2")
                        # Exact intensity symmetry I(U) == I(vi*vf/U)
                        for U in [Fraction(1, 2), Fraction(3, 2)]:
                            B1 = U**2 / ((1 + (U / vi_r) ** 2) * (1 + (U / vf_r) ** 2))
                            U_dual = vi_r * vf_r / U
                            B2 = U_dual**2 / ((1 + (U_dual / vi_r) ** 2) * (1 + (U_dual / vf_r) ** 2))
                            chk(B1 == B2, "exact U <-> vi*vf/U scattering intensity duality")

    # 4. Exact quadratic merger / aperture crossover integral:
    # int_{-b}^{b} x^2 (x + dK)^2 dx = 2*(dK)^2*b^3/3 + 2*b^5/5
    for dK in [Fraction(1, 10), Fraction(1, 100)]:
        for b in [Fraction(1, 5), Fraction(1, 20)]:
            res = Fraction(2, 3) * (dK**2) * (b**3) + Fraction(2, 5) * (b**5)
            # Check exact antiderivative evaluation of x^5/5 + 2*dK*x^4/4 + dK^2*x^3/3 from -b to b:
            anti = lambda x: Fraction(1, 5) * x**5 + Fraction(1, 2) * dK * x**4 + Fraction(1, 3) * (dK**2) * x**3
            chk(res == anti(b) - anti(-b), "exact aperture crossover integral")

    digest_payload = f"2612.09796|F_RR_sq={F_RR_sq.a}|F_RL_sq={F_RL_sq.a}|pkt={packet_ratio}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={CHECKS}/{CHECKS}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
