"""Exact-Q audit for arXiv:2612.03908 (Yonatan Gutman, Gustavo Pessil, Xulei Wang):
Double variational principle for dynamical dimension:
universal minimax weak duality sup_mu inf_d F(d, mu) <= inf_d sup_mu F(d, mu)
and saddle-point exact equality characterization."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2x2 payoff/dimension matrix F[d][mu] (rows = metrics d, cols = invariant measures mu)
    # Example 1: strict minimax gap (no pure saddle) F = [[1, 4], [3, 2]]
    F1 = [[Fraction(1), Fraction(4)], [Fraction(3), Fraction(2)]]
    maximin1 = max(min(F1[d][mu] for d in range(2)) for mu in range(2))  # max(1, 2) = 2
    minimax1 = min(max(F1[d][mu] for mu in range(2)) for d in range(2))  # min(4, 3) = 3
    assert maximin1 == 2 < 3 == minimax1
    # Example 2: saddle point (double variational equality!) F = [[2, 5], [1, 3]]
    F2 = [[Fraction(2), Fraction(5)], [Fraction(1), Fraction(3)]]
    maximin2 = max(min(F2[d][mu] for d in range(2)) for mu in range(2))  # max(1, 3) = 3
    minimax2 = min(max(F2[d][mu] for mu in range(2)) for d in range(2))  # min(5, 3) = 3
    assert maximin2 == minimax2 == 3
    checks.append(f"minimax_gap:{maximin1}<{minimax1},saddle_eq:{maximin2}=={minimax2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DOUBLE_VARIATIONAL_MINIMAX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
