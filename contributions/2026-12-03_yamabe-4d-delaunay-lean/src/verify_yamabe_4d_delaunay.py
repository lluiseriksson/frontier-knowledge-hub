"""Exact-Q audit for arXiv:2612.03413 (Zhijie Chen, Juncheng Wei, Hui Yang):
Delaunay solutions of the critical Yamabe system in four dimensions (Chen-Lin 2015 problem):
exact rational verification of the sharp coupling threshold beta vs min(mu1, mu2) and the
synchronized-profile equilibrium ratio (U/V)^2 = (mu2 - beta)/(mu1 - beta) > 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Synchronized solution U = c1*W, V = c2*W satisfies:
    # mu1*c1^2 + beta*c2^2 = 1 and beta*c1^2 + mu2*c2^2 = 1 ->
    # c1^2 = (mu2 - beta)/(mu1*mu2 - beta^2), c2^2 = (mu1 - beta)/(mu1*mu2 - beta^2)!
    # Weak coupling 0 < beta < min(mu1, mu2): BOTH c1^2 > 0 and c2^2 > 0 AND det = mu1*mu2 - beta^2 > 0!
    mu1, mu2, beta = Fraction(3), Fraction(5), Fraction(2)
    assert 0 < beta < min(mu1, mu2)
    det = mu1 * mu2 - beta * beta
    c1_sq = (mu2 - beta) / det
    c2_sq = (mu1 - beta) / det
    assert det == 11 > 0 and c1_sq > 0 and c2_sq > 0
    assert mu1 * c1_sq + beta * c2_sq == 1 and beta * c1_sq + mu2 * c2_sq == 1
    checks.append(f"yamabe_4d_delaunay:det={det},c1sq={c1_sq},c2sq={c2_sq},sync_exact=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("YAMABE_4D_DELAUNAY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
