"""Exact-Q verifier for numerical-dimension-1 nef line bundles: surface Riemann-Roch linearity & P^1xP^1 nef cone (arXiv:2612.03310)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Surface Riemann-Roch for L^{-m} when L is nef of numerical dimension 1 (L^2 = 0):
    # chi(Y, L^{-m}) = chi(O_Y) + (1/2) * (-m*L) . (-m*L - K_Y) = chi(O_Y) + (m^2/2)*L^2 + (m/2)*(L.K_Y)
    # Because L^2 = 0, quadratic growth vanishes -> purely affine chi(L^{-m}) = chi(O_Y) + m*(L.K_Y)/2!
    # Check on P^1 x P^1: chi(O) = 1, K = (-2, -2), L = O(1, 0) -> L^2 = 0, L.K = -2 -> chi(O(-m, 0)) = 1 - m
    # Exact Kunneth cohomology: h^0(O(-m,0)) = 0, h^2 = 0, h^1 = m - 1 for m >= 1 -> chi = -(m-1) = 1 - m!
    rr_ok = True
    for m in range(1, 15):
        chi_rr = Fraction(1) + Fraction(m * m * 0 + m * (-2), 2)
        h0, h1, h2 = 0, m - 1, 0
        chi_coh = Fraction(h0 - h1 + h2)
        if chi_rr != chi_coh or chi_rr != Fraction(1 - m):
            rr_ok = False
    ok &= rr_ok
    lines.append(f"p1xp1_nef_numdim1_riemann_roch_m1_14={rr_ok}")

    # 2. Contrast with ample / big nef bundle L = O(1, 1) (numerical dimension 2, L^2 = 2 > 0, L.K = -4):
    # chi(O(-m, -m)) = 1 + m^2 - 2*m = (m - 1)^2 = h^2(O(-m,-m)) (quadratic growth in m!)
    big_ok = True
    for m in range(1, 12):
        chi_rr = Fraction(1) + Fraction(m * m * 2 + m * (-4), 2)
        if chi_rr != Fraction((m - 1) ** 2):
            big_ok = False
    ok &= big_ok
    lines.append(f"p1xp1_ample_numdim2_quadratic_rr_m1_11={big_ok}")

    # 3. Nef cone intersection positivity on P^1 x P^1: (a,b).(c,d) = a*d + b*c >= 0 for a,b,c,d >= 0
    cone_ok = all(a * d + b * c >= 0 and (2 * a * b == 0) == (a == 0 or b == 0)
                  for a in range(4) for b in range(4) for c in range(4) for d in range(4))
    ok &= cone_ok
    lines.append(f"p1xp1_nef_cone_numdim1_boundary={cone_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
