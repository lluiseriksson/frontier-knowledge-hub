"""Exact-Q audit for arXiv:2612.01704 (Yongxin Gao, Xiaohe Hu, Zicong Yang, Zehua Zhou):
Complex symmetry of composition operators induced by disk automorphisms on Bergman space A^2(D):
exact Mobius involution phi_a(phi_a(z)) == z for phi_a(z) = (a - z)/(1 - a*z)
and unit-disk preservation (|a| < 1, |z| < 1 => |phi_a(z)| < 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact disk-automorphism involution phi_a(z) = (a - z) / (1 - a*z) for |a| < 1, |z| < 1
    for a in [Fraction(1, 2), Fraction(-2, 5), Fraction(3, 7)]:
        for z in [Fraction(1, 3), Fraction(-3, 4), Fraction(2, 5)]:
            w = (a - z) / (1 - a * z)
            assert abs(w) < 1
            z2 = (a - w) / (1 - a * w)
            assert z2 == z
    checks.append("bergman_mobius_involution=9/9")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BERGMAN_MOBIUS_INVOLUTION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
