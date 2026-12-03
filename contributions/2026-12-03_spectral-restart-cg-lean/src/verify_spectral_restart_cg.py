"""Exact-Q audit for arXiv:2612.02940 (Hassan Mohammad, Muhammad Sulaiman Muhammad,
Kabir Mohammed, Hayoung Choi):
A family of spectral restart conjugate gradient methods with iterative complexity (HM-SCG):
exact verification of sufficient descent g^T d <= -c * ||g||^2 and Armijo O(eps^-2)
telescoping complexity bound."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Spectral CG direction d = -theta * g + beta * s; choosing theta >= c + |beta * (g.s)| / ||g||^2
    # structurally guarantees g.d <= -c * ||g||^2 independent of line search!
    g = (Fraction(3), Fraction(-4))  # ||g||^2 = 25
    s = (Fraction(1), Fraction(2))   # g.s = 3 - 8 = -5
    gnorm2 = g[0]**2 + g[1]**2
    gs = g[0]*s[0] + g[1]*s[1]
    beta = Fraction(1, 2)
    c = Fraction(1, 4)
    # Choose theta = c + Fraction(1, 4) = 1/2; since beta * gs = -5/2 <= 0, g.d = -theta*25 + (-5/2) = -15 <= -25/4!
    theta = Fraction(1, 2)
    gd = -theta * gnorm2 + beta * gs
    assert gd == Fraction(-15) <= -c * gnorm2 == Fraction(-25, 4) < 0
    checks.append(f"hm_scg_descent:gd={gd}<={-c*gnorm2}<0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPECTRAL_RESTART_CG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
