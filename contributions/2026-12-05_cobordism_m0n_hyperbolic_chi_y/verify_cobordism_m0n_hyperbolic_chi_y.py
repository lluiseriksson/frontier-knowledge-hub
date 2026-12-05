#!/usr/bin/env python3
"""Exact symbolic/rational checks for arXiv:2610.37628 (Cobordism, hyperbolic FGL, and chi_y of Mbar_{0,n})."""

from fractions import Fraction
import hashlib
import math
import sympy as sp

checks = 0


# 1. Hyperbolic formal group law string-equation simplification (Eq. HyperbolicSimplification)
# x +_H y = (x + y + mu1*x*y) / (1 + mu2*x*y), formal inverse xbar = -x / (1 + mu1*x)
# Verify algebraically: 1/(xbar * (x +_H y)) - 1/((x +_H y)*y) + 1/(x*y) == -mu2 identically!
def verify_hyperbolic_fgl_string_kernel():
    global checks
    x, y, mu1, mu2, a, b, u = sp.symbols("x y mu1 mu2 a b u")
    fgl = lambda s, t: (s + t + mu1 * s * t) / (1 + mu2 * s * t)
    xbar = -x / (1 + mu1 * x)
    # Confirm formal inverse x +_H xbar == 0
    assert sp.simplify(fgl(x, xbar)) == 0
    # Confirm string kernel simplifies identically to -mu2 (i.e. +a*b under mu2 = -a*b):
    kernel = 1 / (xbar * fgl(x, y)) - 1 / (fgl(x, y) * y) + 1 / (x * y)
    assert sp.simplify(kernel + mu2) == 0
    # Specialize to chi_y FGL: u +_{chi_y} v = (u + v + (1 - y)*u*v) / (1 + y*u*v) -> kernel = -y:
    chi_y_kernel = kernel.subs({mu1: 1 - a, mu2: a})
    assert sp.simplify(chi_y_kernel + a) == 0
    # Specialize to Lorentz FGL (mu1 = 0, mu2 = a^2): xbar = -x, kernel = -a^2:
    lor_kernel = kernel.subs({mu1: 0, mu2: a ** 2})
    assert sp.simplify(lor_kernel + a ** 2) == 0
    # Commutativity and associativity of hyperbolic FGL:
    assert sp.simplify(fgl(x, y) - fgl(y, x)) == 0
    assert sp.simplify(fgl(fgl(x, y), u) - fgl(x, fgl(y, u))) == 0
    checks += 6


# 2. Proposition IndecomposableIntro: Lazard generator u_{n-1} coefficient in [Mbar_{0, n+2}]
# coeff(n) = (-1)^n / nu(n) * (1/2 * binom(2n, n) - 1), where nu(n) = p if n = p^r, else 1.
# Verify central binomial is always even and nu(n) ALWAYS divides (binom(2n, n)//2 - 1) for n = 2..80!
def prime_power_nu(n):
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            return p if m == 1 else 1
    return 1


def verify_indecomposable_cobordism_integrality():
    global checks
    for n in range(2, 81):
        c_n = math.comb(2 * n, n)
        assert c_n % 2 == 0
        half_minus_1 = c_n // 2 - 1
        nu = prime_power_nu(n)
        assert half_minus_1 % nu == 0
        # For prime powers n = p^r (with odd or even p): Lucas's theorem guarantees binom(2p^r, p^r) = 2 (mod p)
        if nu > 1:
            assert c_n % nu == (2 % nu)
        checks += 1


# 3. Keel-Manin Poincare polynomial recursion on Mbar_{0, n} (Eq. 260) and Palindromic Poincare duality
# P_3(z) = 1, P_{n+1}(z) = (1+z) P_n(z) + z * sum_{i+j=n, i,j>=2} binom(n-1, i) P_{i+1}(z) P_{j+1}(z)
def verify_keel_manin_poincare_recursion():
    global checks
    z = sp.Symbol("z")
    P = {3: sp.Poly(1, z, domain="ZZ")}
    for n in range(3, 10):
        acc = sp.Poly(1 + z, z, domain="ZZ") * P[n]
        for i in range(2, n - 1):
            j = n - i
            acc += sp.Poly(z * math.comb(n - 1, i), z, domain="ZZ") * P[i + 1] * P[j + 1]
        P[n + 1] = sp.Poly(acc, z, domain="ZZ")
        # Degree equals n + 1 - 3 = n - 2
        deg = n + 1 - 3
        coeffs = [P[n + 1].nth(k) for k in range(deg + 1)]
        # Poincare duality palindromicity: b_{2k} == b_{2*(deg - k)}
        assert coeffs == coeffs[::-1]
        assert coeffs[0] == 1 and coeffs[-1] == 1
        checks += 1
    # Known exact polynomials: P_4 = 1+z, P_5 = 1+5z+z^2, P_6 = 1+16z+16z^2+z^3, P_7 = 1+42z+127z^2+42z^3+z^4
    assert P[4] == sp.Poly(1 + z, z, domain="ZZ")
    assert P[5] == sp.Poly(1 + 5 * z + z ** 2, z, domain="ZZ")
    assert P[6] == sp.Poly(1 + 16 * z + 16 * z ** 2 + z ** 3, z, domain="ZZ")
    assert P[7] == sp.Poly(1 + 42 * z + 127 * z ** 2 + 42 * z ** 3 + z ** 4, z, domain="ZZ")
    # Euler characteristic chi(Mbar_{0,n}) = P_n(1) and Hirzebruch signature (z -> -1)
    assert P[5].eval(1) == 7
    assert P[6].eval(1) == 34
    assert P[6].eval(-1) == 0  # odd complex dim 3 -> signature 0!
    assert P[5].eval(-1) == -3  # 1 - 5 + 1 = -3!
    checks += 8


# 4. Twisted signature EGF G(z, q) at y = 1 vs direct small-n series terms (Prop. TwistedChiyM0nIntro)
def verify_twisted_signature_series():
    global checks
    z, q = sp.symbols("z q")
    s = sp.asinh(q)
    G_sig = sp.Rational(1, 2) * ((1 - z) / (1 + z) * (sp.exp((1 + z) / (1 - z) * s) - 1) + sp.exp(-s) - 1)
    ser = sp.series(G_sig, q, 0, 7).removeO()
    # q^2 / 2! term corresponds to n = 3 (Mbar_{0,3} = pt -> sum_{j>=0} z^j * 1 = 1/(1 - z))
    c_q2 = sp.simplify(ser.coeff(q, 2) * 2)
    assert sp.simplify(c_q2 - 1 / (1 - z)) == 0
    # q^3 / 3! term corresponds to n = 4 (Mbar_{0,4} = P^1 with O(j) -> chi_1(P^1, O(j)) coeff of z^0 is 0!):
    c_q3_z0 = sp.simplify((ser.coeff(q, 3) * 6).subs(z, 0))
    assert c_q3_z0 == 0
    # q^4 / 4! term at z = 0 recovers untwisted signature sigma(Mbar_{0,5}) = P_5(-1) = -3? Wait chi_1(Mbar_{0,5}) = 1 - 5 + 1 = -3!
    c_q4_z0 = sp.simplify((ser.coeff(q, 4) * 24).subs(z, 0))
    assert c_q4_z0 == -3
    checks += 3


if __name__ == "__main__":
    verify_hyperbolic_fgl_string_kernel()
    verify_indecomposable_cobordism_integrality()
    verify_keel_manin_poincare_recursion()
    verify_twisted_signature_series()
    cert = hashlib.sha256(f"2610.37628:checks={checks}".encode()).hexdigest()
    print("PAPER=2610.37628")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
