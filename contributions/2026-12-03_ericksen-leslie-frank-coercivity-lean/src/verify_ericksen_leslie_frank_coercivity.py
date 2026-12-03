"""Exact-Q audit for arXiv:2612.04344 (Feng, Grotowski, Hong, van der Heide, Wu):
Stochastic Ericksen-Leslie system with general unequal Frank constants (k1, k2, k3)
and Ginzburg-Landau unit-director penalization."""
from fractions import Fraction
import hashlib

def frank_energy(k1, k2, k3, s, t, b):
    return k1 * s + k2 * t + k3 * b

def gl_penalty(dx, dy, dz, eps):
    norm_sq = dx**2 + dy**2 + dz**2
    return (norm_sq - 1)**2 / (4 * eps**2)

def main():
    checks = []
    # Unequal Frank constants k1=3/2 (splay), k2=1 (twist), k3=5/2 (bend)
    k1, k2, k3 = Fraction(3, 2), Fraction(1, 1), Fraction(5, 2)
    kmin, kmax = min(k1, k2, k3), max(k1, k2, k3)
    s, t, b = Fraction(4, 9), Fraction(1, 3), Fraction(2, 9)
    ef = frank_energy(k1, k2, k3, s, t, b)
    edir = s + t + b
    assert edir == 1
    assert kmin * edir <= ef <= kmax * edir
    assert ef == Fraction(14, 9)
    checks.append(f"frank_E={ef},bounds=[{kmin*edir},{kmax*edir}]")

    # Unit director on S^2: (2/3, 2/3, 1/3) -> |d|^2 = 1 -> GL penalty = 0
    p_unit = gl_penalty(Fraction(2, 3), Fraction(2, 3), Fraction(1, 3), Fraction(1, 10))
    assert p_unit == 0
    # Off-sphere perturbation (3/4, 2/3, 1/3) -> |d|^2 = 161/144 -> strictly positive
    p_off = gl_penalty(Fraction(3, 4), Fraction(2, 3), Fraction(1, 3), Fraction(1, 10))
    assert p_off == Fraction(7225, 20736) > 0
    checks.append(f"GL_unit={p_unit},GL_off={p_off}")

    # Monotone penalization blow-up as eps shrinks (1/10 -> 1/20): 4x increase
    p_off2 = gl_penalty(Fraction(3, 4), Fraction(2, 3), Fraction(1, 3), Fraction(1, 20))
    assert p_off2 == 4 * p_off
    checks.append(f"GL_scaling_ratio={p_off2 / p_off}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ERICKSEN_LESLIE_FRANK:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
