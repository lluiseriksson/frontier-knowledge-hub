"""Exact-Q verifier for sharp p=4 p-Laplacian monotonicity coercivity constant 1/4 & Holder conjugates (arXiv:2612.04064)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact sharp p=4 p-Laplacian monotonicity coercivity:
    # (a^3 - b^3)*(a - b) >= (1/4)*(a - b)^4 with exact remainder (3/4)*((a - b)*(a + b))^2 >= 0!
    coerc_ok = True
    for a in [Fraction(-3), Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(2), Fraction(5, 2)]:
        for b in [Fraction(-2), Fraction(-1), Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
            lhs = (a ** 3 - b ** 3) * (a - b)
            rhs = Fraction(1, 4) * ((a - b) ** 4)
            rem = Fraction(3, 4) * (((a - b) * (a + b)) ** 2)
            if lhs - rhs != rem or lhs < rhs:
                coerc_ok = False
    # Exact sharpness witness at a = 1, b = -1: lhs = 4 = (1/4)*16 = rhs!
    sharp_ok = ((Fraction(1) ** 3 - Fraction(-1) ** 3) * (Fraction(1) - Fraction(-1)) == Fraction(1, 4) * (Fraction(2) ** 4))
    ok &= (coerc_ok and sharp_ok)
    lines.append(f"p4_laplacian_sharp_coercivity_1_4: grid={coerc_ok} sharp_at_pm1={sharp_ok}")

    # 2. Holder conjugate pairs (p, p') with 1/p + 1/p' = 1 across singular (1 < p < 2) and degenerate (p > 2) regimes
    p_list = [Fraction(3, 2), Fraction(5, 3), Fraction(2), Fraction(3), Fraction(4), Fraction(5)]
    hol_ok = True
    for p in p_list:
        pp = p / (p - 1)
        if Fraction(1) / p + Fraction(1) / pp != 1:
            hol_ok = False
    ok &= hol_ok
    lines.append(f"holder_conjugates_singular_and_degenerate_ok={hol_ok}")

    # 3. Parabolic intrinsic scaling exponent for p-Laplace: time scale t ~ r^2 * lambda^{2-p}
    # At p = 2 (heat equation): 2 - p = 0 (classical parabolic scaling t ~ r^2).
    # For degenerate p = 4: 2 - p = -2; for singular p = 3/2: 2 - p = +1/2.
    sc_ok = (2 - Fraction(2) == 0 and 2 - Fraction(4) == -2 and 2 - Fraction(3, 2) == Fraction(1, 2))
    ok &= sc_ok
    lines.append(f"parabolic_intrinsic_scaling_exponents={sc_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
