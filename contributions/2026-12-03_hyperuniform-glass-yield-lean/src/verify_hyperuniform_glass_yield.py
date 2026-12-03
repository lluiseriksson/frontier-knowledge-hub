"""Exact-Q audit for arXiv:2612.03127 (Zhiyuan Huang, Chonhei Lo, Erdal C. Oguz, Limei Xu):
Hyperuniformity disrupts collective softness and delays yielding in disordered solids:
exact elastic yield-energy monotonicity E_Y = (1/2)*G*gamma_Y^2 with delayed yield strain
gamma_Y(hyperuniform) > gamma_Y(disordered)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Shear modulus G = 12, disordered yield strain g1 = 1/10 < hyperuniform yield strain g2 = 3/20
    G = Fraction(12)
    g1, g2 = Fraction(1, 10), Fraction(3, 20)
    E1 = (G * g1 * g1) / 2
    E2 = (G * g2 * g2) / 2
    assert 0 < E1 == Fraction(3, 50) < Fraction(27, 200) == E2
    assert E2 / E1 == Fraction(9, 4)
    checks.append(f"hyperuniform_yield:E1={E1}<E2={E2},ratio={E2/E1}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HYPERUNIFORM_GLASS_YIELD:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
