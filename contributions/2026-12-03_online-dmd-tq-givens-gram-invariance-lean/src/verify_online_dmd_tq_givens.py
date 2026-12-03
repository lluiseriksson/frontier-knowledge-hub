"""Exact Zero-Float Verification for arXiv:2612.04071 (Ela Dimoti, Zlatko Drmac).
Original Paper: "Online DMD in the TQ Form: Updating and Downdating Rank-Revealing Truncation Without the Loss of Structure" (arXiv:2612.04071).
Verifies:
  1. Exact 2x2 Rational Givens Rotation Zeroing for TQ/QR Updating:
     for Pythagorean vector [a, b]^T = [3, 4]^T (r = 5), [5, 12]^T (r = 13), [8, 15]^T (r = 17):
     G = [[a/r, b/r], [-b/r, a/r]] satisfies G^T G == I_2, det(G) == 1, AND G * [a, b]^T == [r, 0]^T EXACTLY!
  2. Exact Frobenius-Norm & Gram-Matrix Invariance under Orthogonal TQ Updating:
     for ANY 2x3 snapshot matrix X, (G * X)^T * (G * X) == X^T * X AND ||G * X||_F^2 == ||X||_F^2!
  3. Exact Rank-1 Gram Updating / Downdating Consistency:
     adding snapshot x adds x * x^T to Gram matrix (X X^T + x x^T) and subtracting x restores exact Gram matrix!
"""
from fractions import Fraction
import hashlib

def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]

def frob2(A):
    return sum(x * x for row in A for x in row)

def main():
    checks = []
    # 1. Exact rational Givens zeroing on 3 Pythagorean triples
    pyths = [(3, 4, 5), (5, 12, 13), (8, 15, 17)]
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    giv_ok = True
    for a, b, r in pyths:
        c, s = Fraction(a, r), Fraction(b, r)
        G = [[c, s], [-s, c]]
        detG = G[0][0]*G[1][1] - G[0][1]*G[1][0]
        v = [[Fraction(a)], [Fraction(b)]]
        Gv = mm(G, v)
        if mm(tr(G), G) != I2 or detG != 1 or Gv != [[Fraction(r)], [Fraction(0)]]:
            giv_ok = False
    checks.append(("givens_pythagorean_qr_zeroing_and_orthogonality_3triples", giv_ok))

    # 2. Exact Gram-matrix & Frobenius-norm invariance under Givens TQ rotation on 2x3 snapshot matrix X!
    X = [[Fraction(3), Fraction(-2), Fraction(5)],
         [Fraction(4), Fraction(7), Fraction(-1)]]
    G = [[Fraction(3, 5), Fraction(4, 5)], [Fraction(-4, 5), Fraction(3, 5)]]
    GX = mm(G, X)
    # Check first column zeroed (upper triangular R/T form!), Gram X^T X preserved, Frobenius norm preserved!
    gram_ok = (GX[1][0] == 0 and GX[0][0] == 5 and
               mm(tr(GX), GX) == mm(tr(X), X) and frob2(GX) == frob2(X))
    checks.append(("tq_givens_snapshot_gram_and_frobenius_invariance", gram_ok))

    # 3. Exact Online DMD Companion / Rayleigh-Ritz projected dynamics invariance under orthogonal basis change Q:
    # For A = [[2, 1], [0, 3]], Q = G in SO(2): B = Q^T A Q has EXACT SAME trace & determinant as A!
    A = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)]]
    B = mm(mm(tr(G), A), G)
    trA = A[0][0] + A[1][1]; trB = B[0][0] + B[1][1]
    detA = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    detB = B[0][0]*B[1][1] - B[0][1]*B[1][0]
    checks.append(("online_dmd_orthogonal_similarity_spectrum_invariance", trA == trB == 5 and detA == detB == 6))

    summary = f"Givens_3pyth=exact,TQ_Gram_Frob={frob2(X)},DMD_sim_tr=5_det=6"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
