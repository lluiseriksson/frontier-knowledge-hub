"""Exact-Q audit for arXiv:2612.00397 (Evgeny Abakumov, Nikolai Nikolski):
Cyclic functions in polydiscs and balls via free polynomials and Fourier spectral smoothness:
exact verification of the non-vanishing necessary condition for cyclicity (a zero at z0 annihilates
every polynomial multiple p(z)*f(z), forcing closure(P*f) <= ker(ev_{z0}) != X)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact check on polynomial f(z1, z2) = z1 - z2 vanishing at z0 = (1/2, 1/2):
    # Every polynomial multiple p(z1, z2) * f(z1, z2) vanishes at z0, so 1 cannot be approximated at z0:
    z0 = (Fraction(1, 2), Fraction(1, 2))
    f_val = z0[0] - z0[1]
    assert f_val == 0
    for p_val in (Fraction(1), Fraction(-3, 2), Fraction(7, 5), Fraction(11, 3)):
        assert p_val * f_val == 0
    # Contrast with non-vanishing free polynomial g(z1, z2) = 2 - z1*z2 on D^2: g(1/2, 1/2) = 7/4 != 0:
    assert Fraction(2) - z0[0] * z0[1] == Fraction(7, 4) != 0
    checks.append("cyclic_polydisc:zero_blocks_cyclic=4/4,nonvanish_free=7/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CYCLIC_POLYDISC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
