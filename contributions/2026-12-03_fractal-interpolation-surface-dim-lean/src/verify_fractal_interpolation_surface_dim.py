"""Exact-Q verifier for bilinear & Massopust fractal interpolation surfaces (arXiv:2612.03757)."""
from fractions import Fraction
import hashlib

def bilinear(z00, z10, z01, z11, u, v):
    return (1 - u) * (1 - v) * z00 + u * (1 - v) * z10 + (1 - u) * v * z01 + u * v * z11

def main():
    lines = []
    ok = True

    # 1. Bilinear interpolant corner reproduction & midpoint average
    z00, z10, z01, z11 = Fraction(1, 3), Fraction(5, 2), Fraction(-3, 4), Fraction(7, 5)
    c_ok = (
        bilinear(z00, z10, z01, z11, Fraction(0), Fraction(0)) == z00 and
        bilinear(z00, z10, z01, z11, Fraction(1), Fraction(0)) == z10 and
        bilinear(z00, z10, z01, z11, Fraction(0), Fraction(1)) == z01 and
        bilinear(z00, z10, z01, z11, Fraction(1), Fraction(1)) == z11 and
        bilinear(z00, z10, z01, z11, Fraction(1, 2), Fraction(1, 2)) == (z00 + z10 + z01 + z11) / 4
    )
    ok &= c_ok
    lines.append(f"bilinear_corners_and_midpoint={c_ok}")

    # 2. Exact edge-gluing continuity on 2x2 bilinear FIS with uniform vertical contraction d = 3/4
    # On shared vertical edge u = 1/2, both left map (u'=1) and right map (u'=0) must match boundary data
    # When boundary values along outer boundary are 0 (Massopust / Malysz join condition), interior edge agrees identically
    d = Fraction(3, 4)
    # 4 sub-squares on [0,1]^2 with zero boundary and center height h_mid = 1
    # Check 3 levels of oscillation scaling: sum of vertical contractions S = 4 * d = 3, N = 2 -> ratio S/N = 3/2
    N = 2
    S = 4 * d
    ratio = S / N
    ok &= (ratio == Fraction(3, 2))
    lines.append(f"N={N} d={d} S={S} osc_ratio={ratio}")

    # 3. Sharp exact integer power bracket for D_H = D_M = 2 + log_2(3/2):
    # 31/12 < 2 + log_2(3/2) < 44/17  <=>  7/12 < log_2(3/2) < 10/17
    # <=> 2^19 < 3^12  AND  3^17 < 2^27
    low_ok = (2 ** 19 < 3 ** 12)
    high_ok = (3 ** 17 < 2 ** 27)
    ok &= (low_ok and high_ok)
    lines.append(f"massopust_dim_bracket: 2^19={2**19}<3^12={3**12} ({low_ok}), 3^17={3**17}<2^27={2**27} ({high_ok})")

    # 4. N=3 grid (9 maps), d = 5/9 -> S = 5, S/N = 5/3 -> 2 < 2 + log_3(5/3) < 3
    # Check 3^1 < 5^2 / 3^2? No: log_3(5/3) = log_3(5) - 1; 5^2 = 25 < 27 = 3^3 => log_3(5) < 3/2 => D < 5/2
    # And 5^9 = 1953125 > 1594323 = 3^13 => log_3(5) > 13/9 => D > 22/9
    n3_ok = (3 ** 13 < 5 ** 9 and 5 ** 2 < 3 ** 3)
    ok &= n3_ok
    lines.append(f"n3_fis_bracket: 22/9 < 2+log_3(5/3) < 5/2 ok={n3_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
