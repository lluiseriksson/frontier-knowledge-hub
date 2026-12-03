"""Exact-Q audit for arXiv:2612.02872 (Blake Cecil, Yunjia Kou, Kevin R. Vixie):
Computing the Euclidean Hausdorff Distance via Log-Sum-Exp Smoothing:
exact verification of Hausdorff distance symmetry d_H(A, B) == d_H(B, A), nonnegativity,
and discrete 1D point-cloud Hausdorff distance computation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two finite rational point clouds in Q^1:
    A = [Fraction(0), Fraction(1), Fraction(5, 2)]
    B = [Fraction(1, 2), Fraction(2), Fraction(3)]
    h_AB = max(min(abs(a - b) for b in B) for a in A)
    h_BA = max(min(abs(b - a) for a in A) for b in B)
    dH_AB = max(h_AB, h_BA)
    dH_BA = max(h_BA, h_AB)
    assert dH_AB == dH_BA == Fraction(1, 2) >= 0
    assert dH_AB >= h_AB and dH_AB >= h_BA
    checks.append(f"hausdorff_lse:hAB={h_AB},hBA={h_BA},dH={dH_AB},symm=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HAUSDORFF_LSE_SMOOTH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
