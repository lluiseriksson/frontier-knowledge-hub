"""Exact-Q verifier for arXiv:2612.01714 (Sealed training-recipe gain forecasting rank-preservation check)."""
import hashlib

def main():
    g_a, g_b, err = 18, 10, 3
    assert g_a - err == 15 > 13 == g_b + err
    line = f"recipe_a_lo={g_a - err} recipe_b_hi={g_b + err} margin={(g_a - err) - (g_b + err)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
