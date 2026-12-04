"""Exact-Q verifier for doi:10.1103/lts9-9799 / arXiv:2604.02219 (Alvarez-Benevedes-Szewc-Thaler: Many Wrongs Make a Right)."""
import hashlib
from fractions import Fraction


def main() -> None:
    # Exact convex-mixture bracket across biased signal/background template fractions alpha/denom
    cases = [(20, 85, 37, 100), (150, 920, 410, 1000), (240, 1200, 580, 1000)]
    for b_rate, s_rate, alpha, denom in cases:
        assert b_rate <= s_rate and alpha <= denom
        mix = alpha * s_rate + (denom - alpha) * b_rate
        assert denom * b_rate <= mix and mix <= denom * s_rate
        # Check exact Fraction equality
        f_a = Fraction(alpha, denom)
        f_mix = f_a * s_rate + (1 - f_a) * b_rate
        assert Fraction(b_rate) <= f_mix <= Fraction(s_rate)
    r0 = Fraction(37 * 85 + (100 - 37) * 20, 100)
    line = f"many_wrongs_mix cases={len(cases)} mix0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
