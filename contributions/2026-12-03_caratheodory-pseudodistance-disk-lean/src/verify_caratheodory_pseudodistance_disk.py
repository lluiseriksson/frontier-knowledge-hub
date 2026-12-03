"""Exact-Q verifier for Caratheodory / pseudo-hyperbolic distance identity & Mobius invariance on unit disk (arXiv:2612.04266)."""
from fractions import Fraction
import hashlib

def rho_sq(z, w):
    return ((z - w) / (1 - z * w)) ** 2

def mobius(a, z):
    return (z - a) / (1 - a * z)

def main():
    lines = []
    ok = True

    # 1. Exact Caratheodory / pseudo-hyperbolic identity on (-1, 1):
    # 1 - rho(z, w)^2 == (1 - z^2)*(1 - w^2) / (1 - z*w)^2 > 0
    pts = [Fraction(-3, 4), Fraction(-1, 2), Fraction(-1, 3), Fraction(0), Fraction(1, 4), Fraction(2, 5), Fraction(4, 5)]
    id_ok = True
    for z in pts:
        for w in pts:
            lhs = 1 - rho_sq(z, w)
            rhs = (1 - z * z) * (1 - w * w) / ((1 - z * w) ** 2)
            if lhs != rhs or not (0 < lhs <= 1):
                id_ok = False
    ok &= id_ok
    lines.append(f"caratheodory_pseudohyperbolic_49pairs_identity={id_ok}")

    # 2. Exact Mobius automorphism invariance rho(phi_a(z), phi_a(w)) == rho(z, w)
    mob_ok = True
    for a in [Fraction(-2, 5), Fraction(1, 3), Fraction(3, 5)]:
        for z in [Fraction(-1, 2), Fraction(1, 4)]:
            for w in [Fraction(-1, 3), Fraction(2, 3)]:
                if rho_sq(mobius(a, z), mobius(a, w)) != rho_sq(z, w):
                    mob_ok = False
    ok &= mob_ok
    lines.append(f"caratheodory_mobius_invariance={mob_ok}")

    # 3. Schwarz-Pick contraction for holomorphic self-map f(z) = z^2 on (-1, 1):
    # rho(z^2, w^2) <= rho(z, w) with strict inequality for z != w
    sp_ok = True
    for z in pts:
        for w in pts:
            if z != w and not (rho_sq(z * z, w * w) < rho_sq(z, w)):
                sp_ok = False
    ok &= sp_ok
    lines.append(f"schwarz_pick_contraction_z_squared={sp_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
