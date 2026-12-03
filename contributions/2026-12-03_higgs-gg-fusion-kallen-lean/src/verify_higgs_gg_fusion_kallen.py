"""Exact-Q audit for arXiv:2612.03500 (Zhi-Lei Ma, Hao Liu, Li Zhang, Yong-Liang Yang, Ke-Ran Lu et al.):
Higgs boson production and transition form factors in gamma* gamma* fusion:
exact off-shell Kallen kinematic function lambda(M_H^2, -Q^2, -K^2) =
(M_H^2 + Q^2 + K^2)^2 - 4*Q^2*K^2 > 0 for spacelike virtualities Q^2, K^2 >= 0."""
from fractions import Fraction
import hashlib

def kallen(a, b, c):
    return (a - b - c)**2 - 4 * b * c

def main():
    checks = []
    # Spacelike photon virtualities -Q^2 <= 0, -K^2 <= 0 and Higgs mass^2 M2 > 0:
    # kallen(M2, -Q2, -K2) = (M2 + Q2 + K2)^2 - 4*Q2*K2 = M2^2 + 2*M2*(Q2 + K2) + (Q2 - K2)^2 > 0!
    M2 = Fraction(125**2)
    for Q2, K2 in [(Fraction(0), Fraction(0)), (Fraction(100), Fraction(0)), (Fraction(100), Fraction(225))]:
        lam = kallen(M2, -Q2, -K2)
        assert lam == M2**2 + 2 * M2 * (Q2 + K2) + (Q2 - K2)**2 > 0
    checks.append("higgs_gg_kallen_pos=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HIGGS_GG_FUSION_KALLEN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
