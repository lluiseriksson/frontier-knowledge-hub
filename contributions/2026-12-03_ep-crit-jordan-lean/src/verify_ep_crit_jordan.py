"""Exact-Q audit for arXiv:2612.00922 (Ipsita Mandal):
Exceptional-point criticality beyond the central charge: Logarithmic, Galilean, and Schrodinger field theories:
exact integer verification of order-n Jordan-block nilpotency & fractional dispersion scaling:
an n x n Jordan block H_EP = [[0, 1, ...], ...] at a gap-closing exceptional point satisfies
H_EP^{n-1} != 0 yet H_EP^n == 0, and perturbing the bottom-left corner by k gives characteristic
polynomial lambda^n - k == 0 (fractional dispersion E(k) ~ k^{1/n} with dynamical exponent z = 1/n < 1!)."""
import hashlib

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def main():
    checks = []
    # Verify exact nilpotency index n for order-n Jordan blocks (n = 2, 3, 4):
    for n in (2, 3, 4):
        J = [[1 if j == i + 1 else 0 for j in range(n)] for i in range(n)]
        Z = [[0] * n for _ in range(n)]
        cur = J
        for p in range(1, n):
            assert cur != Z  # J^p != 0 for 1 <= p <= n - 1!
            cur = matmul(cur, J)
        assert cur == Z      # J^n == 0 exact nilpotency!
        # Perturbed matrix J + k * E_{n-1, 0} satisfies (J + k*E)^n == k * I_n (exact lambda^n == k dispersion!):
        k = 7
        H = [row[:] for row in J]
        H[n - 1][0] = k
        curH = H
        for _ in range(n - 1):
            curH = matmul(curH, H)
        kI = [[k if i == j else 0 for j in range(n)] for i in range(n)]
        assert curH == kI
    checks.append("ep_crit_jordan:nilpotency_n2_4=3/3,fractional_disp_kI=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EP_CRIT_JORDAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
