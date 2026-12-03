"""Exact-Q audit for arXiv:2612.03294 (Eric O. Endo, Hans Wang, Lai Zhang, Lenan Zhang):
Phase Transition in a Long-Range Ising Model with Competing Interactions:
exact rational verification of the competing-coupling sign crossover K(r) = 1/r^alpha - lam/r^{alpha'}
for alpha' > alpha > d >= 2: ferromagnetic at long range (r > r_0) even when antiferromagnetic at r = 1 (lam > 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact instance d = 2, alpha = 3, alpha' = 5 (alpha' > alpha > d >= 2), lambda = 2 > 1:
    # At r = 1: K(1) = 1 - 2 = -1 < 0 (antiferromagnetic nearest-neighbor!);
    # For ALL r >= 2: K(r) = 1/r^3 - 2/r^5 = (r^2 - 2)/r^5 > 0 (ferromagnetic tail!):
    lam = Fraction(2)
    K1 = Fraction(1, 1**3) - lam * Fraction(1, 1**5)
    assert K1 == -1 < 0
    for r in range(2, 12):
        Kr = Fraction(1, r**3) - lam * Fraction(1, r**5)
        assert Kr == Fraction(r * r - 2, r**5) > 0
    checks.append("competing_ising_lr:K1=-1<0,K_tail_pos_r2_11=10/10")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COMPETING_ISING_LR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
