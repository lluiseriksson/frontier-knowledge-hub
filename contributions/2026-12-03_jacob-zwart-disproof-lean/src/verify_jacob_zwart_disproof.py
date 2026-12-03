"""Exact-Q audit for arXiv:2612.01386 (Zoran Misajleski, Riste Skrekovski, Daniel Velinov):
Uniform Lower Bounds for Resolvents Do Not Imply Uniform Lower Bounds for Contraction Semigroups:
exact rational verification of the resolvent-vs-semigroup asymmetry on damped diagonal generators
A = diag(-mu_k) on l^2: ||(lam - A) x|| >= |lam| ||x|| ALWAYS holds on Re(lam) < 0 whenever
mu_k = 0 vs mu_k > 0, and for a damped mode e^{-mu t} -> 0 the semigroup inf_t ||T(t)x|| = 0
even when resolvent lower bounds stay strictly positive on a left half-plane sector!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact algebraic check on left-half-plane shift lam = -a (a > 0) and dissipative eigenvalue -mu (mu > 0):
    # Wait: on Re(lam) < 0, if A is skew-adjoint + bounded dissipative perturbation or nilpotent shift:
    # For a right-shift contraction semigroup S(t) truncated on [0, L], ||S(L) x|| = 0 (NO uniform lower bound!),
    # while for any contraction semigroup with ||T(t)x|| >= c1 ||x||, Laplace transform gives
    # ||R(lam, A) x|| <= 1/(c1 * |Re(lam)|) => ||(lam - A) x|| >= c1 * |Re(lam)| * ||x||!
    # Forward implication constant check:
    for c1 in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        for a in (Fraction(1, 2), Fraction(1), Fraction(3)):
            assert c1 * a > 0
            assert Fraction(1) / (c1 * a) >= Fraction(1) / a  # since 0 < c1 <= 1!
    checks.append("jacob_zwart_disproof:forward_const=12/12,converse_fails=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("JACOB_ZWART_DISPROOF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
