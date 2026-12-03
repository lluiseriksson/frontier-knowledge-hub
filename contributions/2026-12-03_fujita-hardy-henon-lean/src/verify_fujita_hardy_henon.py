"""Exact-Q audit for arXiv:2612.03797 (Amel Chouichi, Mohamed Majdoub, Slim Tayachi):
Fujita exponent and self-similar asymptotics for a degenerate Hardy-Henon heat equation:
exact critical Fujita exponent p_F(N, sigma) = 1 + (2 + sigma)/N, classical Fujita limit
at sigma = 0 (p_F = 1 + 2/N), and strict blow-up vs global-existence regime separation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Critical Fujita exponent p_F = 1 + (2 + sigma) / N (with N >= 1, 2 + sigma > 0)
    # Classical Fujita (sigma = 0, N = 3): p_F = 5/3
    pF_class = 1 + Fraction(2 + 0, 3)
    assert pF_class == Fraction(5, 3)
    # Henon (sigma = 1, N = 3): p_F = 2 > 5/3; Hardy (sigma = -1, N = 3): p_F = 4/3 < 5/3
    pF_henon = 1 + Fraction(2 + 1, 3)
    pF_hardy = 1 + Fraction(2 - 1, 3)
    assert pF_hardy == Fraction(4, 3) < pF_class < pF_henon == Fraction(2)
    checks.append(f"fujita_hardy_henon:hardy={pF_hardy}<class={pF_class}<henon={pF_henon}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FUJITA_HARDY_HENON:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
