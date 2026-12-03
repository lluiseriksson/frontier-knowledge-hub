"""Exact-Q audit for arXiv:2612.02885 (Noora Ghadiri, Chloe Richards, Helvi Witek):
Dynamic growth and formation of massive scalar hair in scalar Gauss-Bonnet gravity:
exact rational verification of the Kerr black-hole horizon quadratic Delta(r) = r^2 - 2*M*r + a^2:
1. Exact Vieta relations for outer/inner horizons r_+ = M + s, r_- = M - s (with s^2 = M^2 - a^2):
   r_+ + r_- == 2*M, r_+ * r_- == a^2, and Delta(r_+) == Delta(r_-) == 0;
2. Sub-extremal spin condition 0 <= a < M forces s > 0 -> 0 <= r_- < M < r_+ <= 2*M!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Pythagorean Kerr triples (M, a, s) with M^2 - a^2 == s^2 (exact rational horizons!):
    for M, a, s in ((Fraction(5), Fraction(3), Fraction(4)),
                    (Fraction(13), Fraction(5), Fraction(12)),
                    (Fraction(17), Fraction(8), Fraction(15)),
                    (Fraction(5), Fraction(0), Fraction(5))):  # Schwarzschild a=0!
        rp, rm = M + s, M - s
        assert rp + rm == 2 * M
        assert rp * rm == a * a
        assert rp * rp - 2 * M * rp + a * a == 0
        assert rm * rm - 2 * M * rm + a * a == 0
        assert 0 <= rm <= M <= rp <= 2 * M
    checks.append("kerr_sgb_horizon:pythagorean_kerr_4=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KERR_SGB_HORIZON:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
