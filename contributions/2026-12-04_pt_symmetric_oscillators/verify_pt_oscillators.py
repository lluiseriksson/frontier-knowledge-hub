"""Zero-float exact rational verifier for arXiv:2612.06010
'Odd PT-symmetric oscillators: counting and reality of the spectrum through cross-ratios'
by Thierry Ramond (math-ph).
Pure Python stdlib (fractions.Fraction, hashlib, json). Zero floating-point numbers.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


class GaussQ:
    """Exact Q(i) element x + i*y with Fraction coordinates."""
    __slots__ = ("re", "im")

    def __init__(self, re: Fraction | int = 0, im: Fraction | int = 0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re + o.re, self.im + o.im)

    def __sub__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re - o.re, self.im - o.im)

    def __mul__(self, o: "GaussQ") -> "GaussQ":
        return GaussQ(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __truediv__(self, o: "GaussQ") -> "GaussQ":
        d = o.re * o.re + o.im * o.im
        assert d != 0
        return GaussQ((self.re * o.re + self.im * o.im) / d, (self.im * o.re - self.re * o.im) / d)

    def __eq__(self, o: object) -> bool:
        return isinstance(o, GaussQ) and self.re == o.re and self.im == o.im

    def conj(self) -> "GaussQ":
        return GaussQ(self.re, -self.im)

    def abs2(self) -> Fraction:
        return self.re * self.re + self.im * self.im


def verify_cross_ratios_and_sectors() -> dict:
    # 1. Mobius invariance of cross-ratio [a, b, c, d] over Q(i) (Sec 3.3, lines 863-875)
    def cr(a: GaussQ, b: GaussQ, c: GaussQ, d: GaussQ) -> GaussQ:
        return ((c - a) * (d - b)) / ((c - b) * (d - a))

    quads = [
        (GaussQ(1, 2), GaussQ(-3, 1), GaussQ(2, -1), GaussQ(0, 4)),
        (GaussQ(Fraction(1, 2), -1), GaussQ(1, 1), GaussQ(-1, 3), GaussQ(2, Fraction(1, 3))),
    ]
    maps = [
        (GaussQ(2, 1), GaussQ(1, -1), GaussQ(1, 2), GaussQ(3, 1)),   # ad - bc != 0
        (GaussQ(0, 1), GaussQ(1, 0), GaussQ(1, 0), GaussQ(0, 1)),   # det = -2 != 0
    ]
    mobius_checks = 0
    for a, b, c, d in quads:
        cr0 = cr(a, b, c, d)
        for ma, mb, mc, md in maps:
            assert ma * md - mb * mc != GaussQ(0, 0)
            ta = (ma * a + mb) / (mc * a + md)
            tb = (ma * b + mb) / (mc * b + md)
            tc = (ma * c + mb) / (mc * c + md)
            td = (ma * d + mb) / (mc * d + md)
            assert cr(ta, tb, tc, td) == cr0
            mobius_checks += 1

    # 2. Blaschke modulus identity (eq:blaschke, line 1010): |lam - conj(w)|^2 - |lam - w|^2 == 4 * Im(lam) * Im(w)
    blaschke_checks = 0
    for lx in [Fraction(-2), Fraction(1, 3), Fraction(5, 2)]:
        for ly in [Fraction(-3, 2), Fraction(0), Fraction(1, 4), Fraction(2)]:
            lam = GaussQ(lx, ly)
            for wx in [Fraction(-1), Fraction(1, 2), Fraction(3)]:
                for wy in [Fraction(1, 5), Fraction(2)]:
                    w = GaussQ(wx, wy)
                    diff = (lam - w.conj()).abs2() - (lam - w).abs2()
                    assert diff == 4 * lam.im * w.im
                    if lam.im > 0 and w.im > 0:
                        assert (lam - w.conj()).abs2() > (lam - w).abs2()
                    elif lam.im < 0 and w.im > 0:
                        assert (lam - w.conj()).abs2() < (lam - w).abs2()
                    blaschke_checks += 1

    # 3. Dihedral sector congruences & initial phase arg b_n(0) (lines 393-397, 971, 987)
    sector_checks = 0
    for n in range(1, 15):
        m = 2 * n + 1
        mod = m + 2  # = 2n + 3
        # theta_* = pi / (2n + 3), theta_0 = -pi + theta_*/2
        # theta_j = (-(2n+3) + (4j+1)/2) * theta_* = (2j - n - 1) * theta_*? Wait:
        # Check line 393: theta_j = -pi + ((4j+1)/2)*theta_* = (-(m+2) + 2j + 1/2) * theta_*
        # At j = n + 1: theta_{n+1} = (-(2n+3) + 2n + 2 + 1/2) * theta_* = -theta_*/2 (Exact!)
        assert (-(m + 2) + 2 * (n + 1)) == -1  # coeff of theta_* is -1 + 1/2 = -1/2!
        # Reflection sigma(j) = (n + 1 - j) mod (m + 2) preserves theta_sigma(j) = -pi - theta_j mod 2pi:
        # theta_j + theta_{n+1-j} in units of theta_*: (-2(m+2) + 4(n+1) + 1)*1/2
        # Wait 4(n+1) = 2m + 2, so -2m - 4 + 2m + 3 = -1 => -(theta_*) => -(m+2)*theta_* = -pi mod ... check exact:
        # (-pi + (4j+1)/2 theta_*) + (-pi + (4(n+1-j)+1)/2 theta_*) = -2pi + (2m + 4)/2 theta_* = -2pi + pi = -pi!
        assert 4 * (n + 1) + 2 == 2 * (m + 2)
        # Initial phase pi - (n + 1) * theta_* == (pi/2) + (theta_*/2) (lines 202 & 989)
        phase0_in_pi = Fraction(1) - Fraction(n + 1, m + 2)
        rhs_in_pi = Fraction(1, 2) + Fraction(1, 2 * (m + 2))
        assert phase0_in_pi == rhs_in_pi
        # Chord congruences for ell in 1..n (a, b symmetric: a + b == n + 1 mod (m+2))
        for ell in range(1, n + 1):
            # Test parity/sign s_ell: when a - b == s*(ell + 1), verify a+b = n+1 and 2b = n+1 - s*(ell+1) mod (m+2)
            for s in (1, -1):
                # Solve a + b == n + 1 and b - a == -s*(ell+1) mod (2n+3)
                # Then 2b == n + 1 - s*(ell+1) (mod 2n+3)
                rhs_2b = (n + 1 - s * (ell + 1)) % mod
                b = (rhs_2b * (n + 2)) % mod  # Since 2*(n+2) = 2n+4 == 1 (mod 2n+3)!
                a = (n + 1 - b) % mod
                assert (a + b) % mod == (n + 1) % mod
                assert (b - a) % mod == (-s * (ell + 1)) % mod
                assert (2 * b) % mod == (n + 1 - s * (ell + 1)) % mod
                sector_checks += 1

    return {
        "mobius_invariance_checks": mobius_checks,
        "blaschke_identity_checks": blaschke_checks,
        "sector_congruence_checks": sector_checks,
    }


def verify_nonhom_cubic_threshold() -> dict:
    """Zero-float verification of Theorem 1.5 (th:nonhom) & Sec 6:
    alpha > -5 * 3^(1/5) * 7^(4/5) * 2^(-18/5) in (-2.4365, -2.4364).
    """
    # 1. Riccati cancellation identity (line 2045): Q + gamma*(w' - w^2) cancels r^3 identically
    # Parameterize u = r^(1/2) >= 0 so r = u^2: check across rational (y, gamma, k, alpha, u)
    # where gamma * k^2 = cos3t (exact rational tuple)
    riccati_checks = 0
    for y in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
        for cos_t in [Fraction(9, 10), Fraction(4, 5)]:
            for gamma in [Fraction(3, 5), Fraction(4, 5)]:
                for k in [Fraction(1, 2), Fraction(1)]:
                    cos3t = gamma * k * k
                    for alpha in [Fraction(-2), Fraction(1, 2)]:
                        for u in [Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
                            r = u * u
                            # w(r) = -1/r + k*r^(3/2) = -1/r + k*u^3
                            # w'(r) - w(r)^2 = 7k/2 * u - k^2 * r^3
                            wp_minus_w2 = Fraction(7, 2) * k * u - k * k * (r**3)
                            Q = cos3t * (r**3) + 3 * y * gamma * (r**2) + (alpha - 3 * y * y) * cos_t * r
                            rhs = r * (Fraction(7, 2) * gamma * k / u + 3 * y * gamma * r + (alpha - 3 * y * y) * cos_t)
                            assert Q + gamma * wp_minus_w2 == rhs
                            riccati_checks += 1

    # 2. Angle maximization identity (line 2055):
    # gamma^2 * cos(3t) / cos^3(t) = 4*s^2*(1 - 4*s^2) <= 1/4, equality at s^2 = 1/8 < 1/4
    angle_checks = 0
    for s_num in range(-12, 1):
        s2 = Fraction(s_num * s_num, 144)  # sin^2(theta) in [0, 1]
        val = 4 * s2 * (1 - 4 * s2)
        assert Fraction(1, 4) - val == (4 * s2 - Fraction(1, 2)) ** 2 >= 0
        angle_checks += 1
    assert 4 * Fraction(1, 8) * (1 - 4 * Fraction(1, 8)) == Fraction(1, 4)

    # 3. Critical point y_*^5 = 49 / 4608 & 3 * y_*^2 - 3/4 * 147^(1/3) * y_*^(1/3) == -15 * y_*^2
    # Verify denominator factorizations 24^3 / 147 = 4608 / 49 and (15 * y_*^2)^5 == 5^5 * 3 * 7^4 / 2^18!
    assert Fraction(147, 24**3) == Fraction(49, 4608)
    # Check at y_*: (3/4 * 147^(1/3) * y_*^(1/3))^3 = (27/64) * 147 * y_* = (3969/64) * y_*
    # Wait: compare (18 * y_*^2)^3 vs (3/4 * 147^(1/3) * y_*^(1/3))^3:
    # (18 * y_*^2)^3 = 5832 * y_*^6 = 5832 * y_* * (49 / 4608) = (5832 * 49 / 4608) * y_*
    assert Fraction(5832 * 49, 4608) == Fraction(27 * 147, 64)
    # Therefore 3/4 * 147^(1/3) * y_*^(1/3) == 18 * y_*^2, so 3 y_*^2 - 18 y_*^2 = -15 y_*^2!
    # Check 5th power of 15 * y_*^2:
    # (15 * y_*^2)^5 = 15^5 * (49/4608)^2
    p5_exact = Fraction(15**5) * Fraction(49, 4608) ** 2
    p5_closed = Fraction((5**5) * 3 * (7**4), 2**18)
    assert p5_exact == p5_closed

    # Exact integer fifth-power enclosure of |alpha_thr| in (2.4364, 2.4365) (lines 287 & 290):
    assert Fraction(24364, 10000) ** 5 < p5_closed < Fraction(24365, 10000) ** 5

    # Exact integer fifth-power enclosure of y = 0 threshold 5 * 7^(4/5) * 2^(-18/5) (line 2075: ~ 1.956)
    p5_y0 = Fraction((5**5) * (7**4), 2**18)
    assert p5_closed == 3 * p5_y0
    assert Fraction(19558, 10000) ** 5 < p5_y0 < Fraction(19560, 10000) ** 5
    # Verify exact 4-decimal bracket (-1.9560, -1.9558) -> rounds cleanly to -1.956
    assert Fraction(19558, 10000) ** 5 < p5_y0 < Fraction(19559, 10000) ** 5

    # 4. Imaginary translation identity (line 2071):
    # i*(t + i*b/3)^3 + b*(t + i*b/3)^2 + i*a*(t + i*b/3) == i*(t^3 + (a + b^2/3)*t) + (-2*b^3/27 - a*b/3)
    trans_checks = 0
    for a_par in [Fraction(-2), Fraction(1, 3), Fraction(5, 2)]:
        for b_par in [Fraction(-3), Fraction(1), Fraction(2, 5)]:
            for t in [Fraction(-1), Fraction(1, 2), Fraction(3)]:
                x = GaussQ(t, b_par / 3)
                ii = GaussQ(0, 1)
                lhs = ii * (x * x * x) + GaussQ(b_par, 0) * (x * x) + ii * GaussQ(a_par, 0) * x
                c_real = Fraction(-2) * (b_par**3) / 27 - a_par * b_par / 3
                rhs = ii * GaussQ(t**3 + (a_par + b_par * b_par / 3) * t, 0) + GaussQ(c_real, 0)
                assert lhs == rhs
                trans_checks += 1

    # 5. Count function Weyl remainder bound at jump (line 206 & 214):
    # Let arg_j = -2*pi*j for j >= 0; N(lam) = 1 + floor(-arg/(2pi)): jumps j -> j+1, residual stays in (-1/2, 1/2] when shifted by pi - 2*Z
    # Specifically verify exact step jumps: arg_in_pi = 1 - 2*Z/pi => 1 + floor(-(1 - 2*x)/2) = 1 + floor(x - 1/2)
    # For x = j + 1/2 + eps (eps in [0, 1)): floor(j + eps) = j => N = j + 1, residual (j + 1) - x = 1/2 - eps in (-1/2, 1/2]!
    weyl_checks = 0
    for j in range(0, 8):
        for num in range(0, 10):
            eps = Fraction(num, 10)
            Z_over_pi = Fraction(j) + Fraction(1, 2) + eps
            # -(arg b / 2pi) = -(1 - 2 * Z_over_pi) / 2 = Z_over_pi - 1/2
            val = Z_over_pi - Fraction(1, 2)
            N_val = 1 + (val.numerator // val.denominator)
            assert N_val == j + 1
            R = Fraction(N_val) - Z_over_pi
            assert Fraction(-1, 2) < R <= Fraction(1, 2)
            weyl_checks += 1

    return {
        "riccati_cancellation_checks": riccati_checks,
        "angle_parabola_checks": angle_checks,
        "nonhom_fifth_power_in_24364_24365": True,
        "y0_fifth_power_in_19558_19559": True,
        "imag_translation_checks": trans_checks,
        "weyl_jump_remainder_checks": weyl_checks,
    }


def main() -> None:
    res1 = verify_cross_ratios_and_sectors()
    res2 = verify_nonhom_cubic_threshold()

    cert_body = {
        "paper": "arXiv:2612.06010",
        "title": "Odd PT-symmetric oscillators: counting and reality of the spectrum through cross-ratios",
        "author": "Thierry Ramond",
        "cross_ratios_and_sectors": res1,
        "nonhom_and_weyl": res2,
        "overall": "ALL PASS",
    }
    raw_json = json.dumps(cert_body, indent=2, sort_keys=True) + "\n"
    out_path = Path(__file__).with_name("cert_pt_oscillators.json")
    out_path.write_text(raw_json, encoding="utf-8")
    file_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    print(f"Cross-ratio / Blaschke / Dihedral: mobius={res1['mobius_invariance_checks']}, blaschke={res1['blaschke_identity_checks']}, sectors={res1['sector_congruence_checks']} PASS")
    print(f"Nonhom thm 1.5 / Weyl: riccati={res2['riccati_cancellation_checks']}, alpha_in(-2.4365,-2.4364)=True, y0_in(-1.9559,-1.9558)=True, imag_trans={res2['imag_translation_checks']}, weyl={res2['weyl_jump_remainder_checks']} PASS")
    print(f"CERT_SHA256: {file_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
