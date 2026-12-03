"""Exact-Q verifier for 4D SU(N)/Z_N discrete theta angles & Pontryagin square quadratic refinements (arXiv:2612.02707)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Pontryagin square well-definedness mod 2N for even N, failure for odd N
    for N in [2, 4, 6, 8]:
        all_inv = all(((x + N * k) ** 2 - x ** 2) % (2 * N) == 0 for x in range(N) for k in range(-3, 4))
        ok &= all_inv
        lines.append(f"even_N={N}: x^2_mod_{2*N}_well_defined={all_inv}")

    for N in [3, 5]:
        fails = any(((x + N) ** 2 - x ** 2) % (2 * N) != 0 for x in range(N))
        ok &= fails
        lines.append(f"odd_N={N}: mod_{2*N}_shift_fails_as_expected={fails}")

    # 2. Polarization identity q(x+y) - q(x) - q(y) = 2*a*x*y for quadratic refinements
    pol_ok = True
    for a in [-2, -1, 1, 2, 3]:
        for b in [-1, 0, 1, 2]:
            q = lambda x, a=a, b=b: a * x * x + b * x
            for x in range(-3, 4):
                for y in range(-3, 4):
                    if q(x + y) - q(x) - q(y) != 2 * a * x * y:
                        pol_ok = False
    ok &= pol_ok
    lines.append(f"quadratic_refinement_polarization_grid={pol_ok}")

    # 3. Exact quadratic refinements of Z_2 x Z_2 intersection pairing (Arf invariant: 10 even, 6 odd on Z_2^4; on Z_2^2: 3 even, 1 odd)
    # Pairing b((x1,x2),(y1,y2)) = x1*y2 + x2*y1 mod 2; q(x1,x2) = x1*x2 + c1*x1 + c2*x2 mod 2
    even_arf = 0
    odd_arf = 0
    for c1 in [0, 1]:
        for c2 in [0, 1]:
            zeros = sum(1 for x1 in [0, 1] for x2 in [0, 1] if (x1 * x2 + c1 * x1 + c2 * x2) % 2 == 0)
            # Arf = 0 iff majority (3 of 4) evaluate to 0; Arf = 1 iff 1 of 4 evaluates to 0
            if zeros == 3:
                even_arf += 1
            elif zeros == 1:
                odd_arf += 1
    arf_ok = (even_arf == 3 and odd_arf == 1)
    ok &= arf_ok
    lines.append(f"z2x2_quadratic_refinements: even_arf={even_arf} odd_arf={odd_arf} exact_3_1={arf_ok}")

    # 4. Discrete theta-angle Gauss-sum magnitude squared for SU(2)/Z_2 (N=2, p in Z_4)
    # Z(p) = (1/2) * sum_{x in {0,1}} i^(p * x^2) = (1 + i^p) / 2
    # |Z(p)|^2 for p=0,1,2,3: 1, 1/2, 0, 1/2 -> average = 1/2
    re_i = [1, 0, -1, 0]
    im_i = [0, 1, 0, -1]
    mags = []
    for p in range(4):
        zr = Fraction(1 + re_i[p % 4], 2)
        zi = Fraction(im_i[p % 4], 2)
        mags.append(zr * zr + zi * zi)
    avg_mag = sum(mags) / 4
    su2_ok = (mags == [Fraction(1), Fraction(1, 2), Fraction(0), Fraction(1, 2)] and avg_mag == Fraction(1, 2))
    ok &= su2_ok
    lines.append(f"su2_z2_theta_norms={[str(m) for m in mags]} avg={avg_mag} ok={su2_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
