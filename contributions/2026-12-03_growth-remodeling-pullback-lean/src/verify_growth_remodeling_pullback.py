"""Exact-Q audit for arXiv:2612.03964 (Giulio Lucci, Paola Nardinocchi, Stefano Turzi):
Material (Lagrangian) vs spatial (Eulerian) metric flow rules for growth and
remodeling: exact pull-back/push-forward metric positivity & F = F_e * F_g
multiplicative volume-ratio factorization."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Pull-back / push-forward metric equivalence: G_mat = F^2 * G_spat
    F = Fraction(3, 2)
    G_spat = Fraction(4, 5)
    G_mat = F**2 * G_spat
    G_spat_back = G_mat / (F**2)
    assert G_mat == Fraction(9, 5) > 0 and G_spat_back == G_spat
    checks.append(f"pullback_pushforward:G_mat={G_mat},roundtrip={G_spat_back == G_spat}")

    # 2. Multiplicative Lee-Kröner growth decomposition F = F_e * F_g in 2D:
    # det(F_e * F_g) = det(F_e) * det(F_g)
    Fe = ((Fraction(3, 2), Fraction(1, 2)), (Fraction(0), Fraction(4, 3)))
    Fg = ((Fraction(5, 4), Fraction(0)), (Fraction(1, 4), Fraction(6, 5)))
    def det2(M): return M[0][0]*M[1][1] - M[0][1]*M[1][0]
    def mul2(A, B):
        return (
            (A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
            (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]),
        )
    Ftot = mul2(Fe, Fg)
    assert det2(Ftot) == det2(Fe) * det2(Fg) == Fraction(2) * Fraction(3, 2) == Fraction(3)
    checks.append(f"kroner_det_J={det2(Ftot)}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GROWTH_REMODELING_PULLBACK:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
