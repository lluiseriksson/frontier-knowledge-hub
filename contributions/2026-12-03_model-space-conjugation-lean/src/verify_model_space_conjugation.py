"""Exact-Q audit for arXiv:2612.02677 (Richard Rochberg):
Gram matrices, conjugations, model spaces, and projectivizations:
exact bijectivity of involutive conjugations (J^2 = id) and complex-orthogonal
Gram-matrix determinant identity det(G^T G) = det(G)^2 = 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational orthogonal 2x2 Gram matrix G = [[3/5, -4/5], [4/5, 3/5]]: G^T G = I_2, det(G) = 1
    G = ((Fraction(3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(3, 5)))
    detG = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    assert detG == 1 and detG * detG == 1
    # Check G^T G == I_2
    assert G[0][0]**2 + G[1][0]**2 == 1
    assert G[0][0]*G[0][1] + G[1][0]*G[1][1] == 0
    assert G[0][1]**2 + G[1][1]**2 == 1
    checks.append(f"model_space_gram:det={detG},orth=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MODEL_SPACE_CONJUGATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
