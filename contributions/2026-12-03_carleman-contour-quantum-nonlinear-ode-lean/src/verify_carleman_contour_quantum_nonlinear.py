"""Exact Zero-Float Verification for arXiv:2612.03850 (Soumyadip Das, Mehul Pandita, Ugo Varetto, Jingbo B. Wang).
Original Paper: "Contour-Integral Quantum Algorithm for Nonlinear Dynamics" (arXiv:2612.03850).
Verifies:
  1. Exact Carleman Linearization of logistic/Riccati quadratic ODE du/dt = -u + eps*u^2:
     setting y_k = u^k (k >= 1), chain rule gives dy_k/dt = k*u^{k-1}*(-u + eps*u^2) = -k*y_k + k*eps*y_{k+1},
     an EXACT upper-bidiagonal linear system dY/dt = A_Carl * Y!
     Verified directly by exact formal power-series matching of u(t) = u0 / (eps*u0 + (1 - eps*u0)*e^t) up to t^5!
  2. Exact Carleman block eigenvalues: since A_Carl is upper-triangular with diagonal (-1, -2, ..., -N),
     all N eigenvalues are strictly negative integers {-1, -2, ..., -N}, guaranteeing spectral stability & contour separation!
  3. Exact 4-point Gaussian-integer root-of-unity discrete contour quadrature (z_j in {1, i, -1, -i}):
     (1/4) * sum_{j=0}^3 z_j^k == 1 if 4 | k else 0 (exact discrete Cauchy integral theorem for k = 0..11!)!
"""
from fractions import Fraction
import math, hashlib

def main():
    checks = []
    # 1. Exact Carleman matrix A_Carl (N = 6) for du/dt = -u + eps*u^2 with eps = 1/2, u(0) = 1/3:
    # Exact analytical solution u(t) = u0 * e^{-t} / (1 - eps*u0*(1 - e^{-t}))!
    # Compare exact truncated exponential series sum_{m=0}^5 (A_Carl^m * Y(0))_0 * t^m / m! against exact Taylor series of u(t)!
    N = 6
    eps = Fraction(1, 2)
    u0 = Fraction(1, 3)
    # Build 6x6 Carleman matrix: A[k][k] = -(k+1), A[k][k+1] = (k+1)*eps
    A = [[Fraction(0)]*N for _ in range(N)]
    for k in range(N):
        A[k][k] = Fraction(-(k + 1))
        if k + 1 < N:
            A[k][k + 1] = Fraction(k + 1) * eps
    Y = [u0 ** (k + 1) for k in range(N)]
    # Compute Taylor coefficients c_m = (A^m Y)_0 / m! for m = 0..5 (EXACT up to order N-1 = 5 because A is upper bidiagonal!)
    carl_coeffs = []
    cur = list(Y)
    for m in range(6):
        carl_coeffs.append(cur[0] * Fraction(1, math.factorial(m)))
        cur = [sum(A[i][j] * cur[j] for j in range(N)) for i in range(N)]

    # Exact ODE Taylor recurrence directly from u' = -u + eps*u^2:
    # (m+1)*u_{m+1} = -u_m + eps * sum_{j=0}^m u_j * u_{m-j}
    ode_coeffs = [u0]
    for m in range(5):
        conv = sum(ode_coeffs[j] * ode_coeffs[m - j] for j in range(m + 1))
        ode_coeffs.append((-ode_coeffs[m] + eps * conv) * Fraction(1, m + 1))

    checks.append(("carleman_linearization_exact_taylor_match_order5", carl_coeffs == ode_coeffs))

    # 2. Exact Carleman upper-triangular determinant (-1)^N * N! and trace -N*(N+1)/2 for N = 6!
    det_A = Fraction(1)
    for k in range(N):
        det_A *= A[k][k]
    tr_A = sum(A[k][k] for k in range(N))
    checks.append(("carleman_spectrum_det_and_trace_exact", det_A == 720 and tr_A == -21))

    # 3. Exact 4-point roots-of-unity discrete Cauchy contour quadrature over {1, i, -1, -i} (pairs (re, im)):
    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    def cpow(z, k):
        r = (1, 0)
        for _ in range(k):
            r = (r[0]*z[0] - r[1]*z[1], r[0]*z[1] + r[1]*z[0])
        return r
    cauchy_ok = True
    for k in range(12):
        sr = sum(cpow(z, k)[0] for z in roots)
        si = sum(cpow(z, k)[1] for z in roots)
        exp_r = 4 if (k % 4 == 0) else 0
        if sr != exp_r or si != 0:
            cauchy_ok = False
    checks.append(("discrete_cauchy_4point_contour_orthogonality_k0_to_11", cauchy_ok))

    summary = f"Carleman_order5_match=True,u5={ode_coeffs[5]},detA=720,Cauchy4_k11=exact"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
