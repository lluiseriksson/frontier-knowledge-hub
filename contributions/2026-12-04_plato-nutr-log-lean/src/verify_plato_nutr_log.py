"""Exact-Q verifier for arXiv:2612.05792 (Plato meal-logging Atwater 4-4-9 macronutrient calorie conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Atwater energy law: kcal = 4*carb + 4*prot + 9*fat
    meals = [(50, 30, 15, 455), (40, 25, 10, 350), (60, 40, 20, 580)]
    for c, p, f, kcal in meals:
        assert 4 * c + 4 * p + 9 * f == kcal
        assert 4 * (c + p + f) <= kcal <= 9 * (c + p + f)
    r = Fraction(9 * 15, 455)
    line = f"plato_nutr_log meals={len(meals)} fat_kcal_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
