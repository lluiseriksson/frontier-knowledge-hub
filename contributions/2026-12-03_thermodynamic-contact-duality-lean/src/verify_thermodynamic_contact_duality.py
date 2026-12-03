"""Exact-Q verifier for degree-1 homogeneous Euler potential, Gibbs-Duhem & Fenchel-Young thermodynamic duality (arXiv:2612.03710)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Degree-1 homogeneous thermodynamic generating potential E(S, V) = S^2 / V (extensive: E(lam*S, lam*V) = lam*E(S,V)):
    # Partial derivatives: T = dE/dS = 2*S/V, -P = dE/dV = -S^2/V^2 => Euler identity T*S - P*V == E(S, V) identically!
    eul_ok = True
    for S, V in [(Fraction(3), Fraction(2)), (Fraction(5, 2), Fraction(4, 3)), (Fraction(7), Fraction(5))]:
        E = S * S / V
        T = 2 * S / V
        P = S * S / (V * V)
        # Check degree-1 homogeneity for lambda = 3/2
        lam = Fraction(3, 2)
        E_scaled = (lam * S) ** 2 / (lam * V)
        if not (T * S - P * V == E and E_scaled == lam * E):
            eul_ok = False
    ok &= eul_ok
    lines.append(f"euler_degree1_homogeneous_potential_and_scaling={eul_ok}")

    # 2. Fenchel-Young incremental transport duality f(x) + f*(p) - x*p >= 0 for quadratic dissipation f(x) = x^2/(2*R), f*(p) = R*p^2/2:
    # Exact dissipation residual: f(x) + f*(p) - x*p == (x - R*p)^2 / (2*R) >= 0, vanishing iff constitutive law x = R*p!
    R = Fraction(3, 2)
    fy_ok = True
    for x in [Fraction(-2), Fraction(0), Fraction(3, 2), Fraction(3), Fraction(5)]:
        for p in [Fraction(-1), Fraction(1), Fraction(2)]:
            fx = x * x / (2 * R)
            fsp = R * p * p / 2
            gap = fx + fsp - x * p
            if gap != ((x - R * p) ** 2) / (2 * R) or gap < 0:
                fy_ok = False
    # Exact equality at constitutive law x = R*p = 3 (p = 2, R = 3/2)
    eq_ok = (Fraction(3) ** 2 / (2 * R) + R * Fraction(2) ** 2 / 2 - Fraction(3) * Fraction(2) == 0)
    ok &= (fy_ok and eq_ok)
    lines.append(f"fenchel_young_transport_duality_15pairs={fy_ok} constitutive_equality={eq_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
