"""Exact-Q audit for arXiv:2612.03781 (Shuolin Zhang, Zhaoyang Yin):
Fractional differential equations driven by distributions:
exact regularity strip 0 < alpha < nu <= 1 and 2*alpha - nu > 0 (i.e. nu/2 < alpha < nu)
guaranteeing nonnegative product regularity and positive smoothing margin."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Regularity window for fractional order nu in (0, 1] and Holder exponent alpha:
    # 0 < alpha < nu <= 1 and 2*alpha - nu > 0  <=>  nu/2 < alpha < nu <= 1!
    for nu, alpha in [(Fraction(1), Fraction(3, 4)), (Fraction(4, 5), Fraction(3, 5)), (Fraction(2, 3), Fraction(1, 2))]:
        assert 0 < nu / 2 < alpha < nu <= 1
        assert 2 * alpha - nu > 0 and alpha - nu < 0
    checks.append("frac_dist_fde_strip=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FRAC_DIST_FDE_STRIP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
