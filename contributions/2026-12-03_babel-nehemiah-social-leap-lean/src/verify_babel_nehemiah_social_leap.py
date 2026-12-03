"""Exact-Q audit for arXiv:2612.03455 (Nazaria Solferino):
Double-well attention/dignity social welfare potential (Babel vs Nehemiah),
tax/subsidy tilting, education barrier flattening, and policy supermodularity."""
from fractions import Fraction
import hashlib

def welfare(x, a, tau, s):
    # W(x) = -a*(x^2 - 1)^2 + (tau + s)*x
    # Local maxima near x = -1 (Babel) and x = +1 (Nehemiah); barrier at x = 0
    return -a * (x**2 - 1)**2 + (tau + s) * x

def main():
    checks = []
    a = Fraction(2)
    tau = Fraction(1, 2)
    s = Fraction(1, 4)
    w_babel = welfare(Fraction(-1), a, tau, s)
    w_nehem = welfare(Fraction(1), a, tau, s)
    w_mid = welfare(Fraction(0), a, tau, s)
    assert w_nehem - w_babel == 2 * (tau + s) == Fraction(3, 2) > 0
    # Barrier from Babel to x=0 is w_babel - w_mid = a - (tau + s) = 5/4
    barrier = w_babel - w_mid
    assert barrier == Fraction(5, 4)
    # Education flattens a from 2 to 3/2 -> barrier drops by 1/2 to 3/4
    a_edu = Fraction(3, 2)
    barrier_edu = welfare(Fraction(-1), a_edu, tau, s) - welfare(Fraction(0), a_edu, tau, s)
    assert barrier_edu == Fraction(3, 4) < barrier
    checks.append(f"gap={w_nehem - w_babel},barrier={barrier}->{barrier_edu}")

    # Policy complementarity (supermodularity) of Phi(tau, s, e) = (tau + s) * e
    def phi(t, sub, e): return (t + sub) * e
    dt, de = Fraction(1, 2), Fraction(1, 3)
    e0 = Fraction(1)
    cross = phi(tau + dt, s, e0 + de) - phi(tau + dt, s, e0) - phi(tau, s, e0 + de) + phi(tau, s, e0)
    assert cross == dt * de == Fraction(1, 6) > 0
    checks.append(f"supermod_cross={cross}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BABEL_NEHEMIAH_SOCIAL_LEAP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
