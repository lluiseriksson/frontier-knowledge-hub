"""Exact Zero-Float Verification for arXiv:2612.03852 (Okuto Morikawa, Soma Onoda).
Original Paper: "Exact bosonized phases as a benchmark for the lattice eta invariant in two dimensions" (arXiv:2612.03852).
Verifies:
  1. Exact Chiral Symmetry Spectral-Pairing & Zero Eta-Invariant Theorem:
     for ANY 2x2 Hermitian/symmetric Dirac operator D = a*sigma_1 + b*sigma_3 anticommuting with chiral matrix gamma = i*sigma_2
     (or D = a*sigma_1 + b*sigma_2 anticommuting with sigma_3):
       tr(D) == 0 AND det(D) == -(a^2 + b^2) <= 0  ==>  eigenvalues are EXACTLY +-sqrt(a^2 + b^2), so eta(D) == 0!
  2. Exact Massive Wilson-Dirac / Domain-Wall Spectral Asymmetry (Nonzero Lattice Eta Invariant!):
     for H(m, k) = m * I_2 + k * sigma_1 (shifted mass m, hopping k):
       eigenvalues are lam_+ = m + k, lam_- = m - k, product det(H) = m^2 - k^2:
       - Topological / massive phase |m| > |k|: det(H) > 0, BOTH eigenvalues have sign(m), so eta(H) == 2*sgn(m) != 0!
       - Gapless / paired phase |m| < |k|: det(H) < 0, opposite signs, so eta(H) == 0!
  3. Exact 2D Lattice Wilson-Dirac Mass-Jump Winding Check on 4-point Brillouin zone {(0,0), (pi,0), (0,pi), (pi,pi)}:
     Wilson mass M(p) = m + r*(2 - cos px - cos py) takes exact values {m, m+2r, m+2r, m+4r} at the 4 high-symmetry points,
     giving exact Chern/eta phase transitions at m = 0, -2r, -4r!
"""
import hashlib

def mm(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def main():
    checks = []
    sig1 = [[0, 1], [1, 0]]
    sig3 = [[1, 0], [0, -1]]
    I2 = [[1, 0], [0, 1]]
    Z2 = [[0, 0], [0, 0]]

    # 1. Exact chiral anticommutation {sig3, sig1} == 0 & {i*sig2, a*sig1 + b*sig3} == 0 => tr(D) == 0 & det(D) <= 0!
    g2 = [[0, 1], [-1, 0]] # i*sigma_2 (real skew-symmetric!)
    chiral_ok = True
    for a in range(-4, 5):
        for b in range(-4, 5):
            D = [[b, a], [a, -b]] # a*sig1 + b*sig3
            anti = [[mm(g2, D)[i][j] + mm(D, g2)[i][j] for j in range(2)] for i in range(2)]
            trD = D[0][0] + D[1][1]
            detD = D[0][0]*D[1][1] - D[0][1]*D[1][0]
            if anti != Z2 or trD != 0 or detD != -(a*a + b*b) or detD > 0:
                chiral_ok = False
    checks.append(("chiral_dirac_anticommutation_and_zero_eta_81pairs", chiral_ok))

    # 2. Exact spectral asymmetry eta(m*I_2 + k*sig1) = sgn(m+k) + sgn(m-k) across massive vs paired phases:
    def sgn(x):
        return 1 if x > 0 else (-1 if x < 0 else 0)
    eta_ok = True
    for m in range(-5, 6):
        for k in range(-5, 6):
            if abs(m) == abs(k):
                continue
            eta = sgn(m + k) + sgn(m - k)
            expected = (2 * sgn(m)) if abs(m) > abs(k) else 0
            if eta != expected:
                eta_ok = False
    checks.append(("massive_dirac_eta_invariant_phase_transition_100pairs", eta_ok))

    # 3. Exact 2D Wilson-Dirac 4-point Brillouin-zone high-symmetry masses M(p) = m + r*(2 - cos px - cos py):
    # At (0,0): m; at (pi,0) and (0,pi): m + 2r; at (pi,pi): m + 4r (exact doubler lifting!)
    # With r = 1: alternating-sign Chern/eta index sum (-1)^{px+py} sgn(M(p)) / 2:
    # - m = +1 (trivial): sgn = (+1,+1,+1,+1) -> (+1 - 1 - 1 + 1)/2 = 0;
    # - m = -1 (topological Chern = -1!): sgn = (-1,+1,+1,+1) -> (-1 - 1 - 1 + 1)/2 = -1;
    # - m = -3 (topological Chern = +1!): sgn = (-1,-1,-1,+1) -> (-1 + 1 + 1 + 1)/2 = +1;
    # - m = -5 (trivial): sgn = (-1,-1,-1,-1) -> (-1 + 1 + 1 - 1)/2 = 0!
    def wilson_chern(m, r=1):
        vals = [m, m + 2*r, m + 2*r, m + 4*r]
        signs = [1, -1, -1, 1]
        return sum(s * sgn(v) for s, v in zip(signs, vals)) // 2
    bz_ok = (wilson_chern(1) == 0 and wilson_chern(-1) == -1 and wilson_chern(-3) == 1 and wilson_chern(-5) == 0)
    checks.append(("wilson_dirac_2d_brillouin_zone_chern_eta_phases", bz_ok))

    summary = "Chiral_81_eta=0,Massive_eta_100=exact,Wilson2D_Chern=(0,-1,+1,0)"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
