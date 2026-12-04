"""Exact-Q verifier for arXiv:2612.03664 (Platelet subpopulation dilution in pooled averages)."""
import hashlib
from fractions import Fraction

def main():
    n_sub, n_norm = 50, 950  # 5% abnormal platelet subpopulation
    r_sub = Fraction(4, 5)   # 80% abnormality inside subpopulation
    pooled = (n_sub * r_sub) / (n_sub + n_norm)
    assert pooled == Fraction(1, 25) < r_sub / 10
    line = f"subpop_rate={r_sub} pooled_rate={pooled} dilution_factor={r_sub / pooled}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
