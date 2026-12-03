"""Exact-Q verifier for passive-imaging cross-covariance PSD, coherence bound & 2-surface recovery (arXiv:2612.04202)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Two-surface cross-covariance C_{ij} = sum_{k=1}^2 s_k G(x_i, z_k) G(y_j, z_k)
    # Sources s = (3/2, 5/3) > 0; Surface-1 Green matrix G1 = [[2,1],[1,3]]; Surface-2 G2 = [[1,-1],[2,1]]
    s = [Fraction(3, 2), Fraction(5, 3)]
    G1 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    G2 = [[Fraction(1), Fraction(-1)], [Fraction(2), Fraction(1)]]

    # Auto-covariance on surface 1: C11 = G1 * diag(s) * G1^T (symmetric PSD)
    C11 = [[sum(s[k] * G1[i][k] * G1[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
    # Cross-covariance between surface 1 and surface 2: C12 = G1 * diag(s) * G2^T
    C12 = [[sum(s[k] * G1[i][k] * G2[j][k] for k in range(2)) for j in range(2)] for i in range(2)]

    # Verify strict PSD & Cauchy-Schwarz coherence |C11[0][1]|^2 < C11[0][0]*C11[1][1]
    det_c11 = C11[0][0] * C11[1][1] - C11[0][1] * C11[1][0]
    psd_ok = (C11[0][0] > 0 and C11[1][1] > 0 and det_c11 > 0 and C11[0][1] == C11[1][0])
    ok &= psd_ok
    lines.append(f"surface1_autocovariance: det={det_c11} strict_psd={psd_ok}")

    # 2. Exact recovery of diagonal source vector (s_0, s_1) from two-surface cross-covariance C12
    # Since det(G1) = 5 != 0 and det(G2) = 3 != 0, diag(s) = G1^{-1} * C12 * (G2^T)^{-1} uniquely!
    def inv2(M):
        d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        return [[M[1][1] / d, -M[0][1] / d], [-M[1][0] / d, M[0][0] / d]]

    def mm(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

    G2T = [[G2[j][i] for j in range(2)] for i in range(2)]
    S_rec = mm(mm(inv2(G1), C12), inv2(G2T))
    rec_ok = (
        S_rec[0][0] == s[0] and S_rec[1][1] == s[1] and
        S_rec[0][1] == 0 and S_rec[1][0] == 0
    )
    ok &= rec_ok
    lines.append(f"two_surface_source_recovery: s_rec=({S_rec[0][0]}, {S_rec[1][1]}) offdiag=0 ok={rec_ok}")

    # 3. Exact Lagrange coherence gap C(x,x)*C(y,y) - C(x,y)^2 = s0*s1*(det G1)^2
    gap_exact = s[0] * s[1] * (Fraction(5) ** 2)
    lag_ok = (det_c11 == gap_exact)
    ok &= lag_ok
    lines.append(f"coherence_lagrange_det: det_C11={det_c11} s0*s1*detG1^2={gap_exact} ok={lag_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
