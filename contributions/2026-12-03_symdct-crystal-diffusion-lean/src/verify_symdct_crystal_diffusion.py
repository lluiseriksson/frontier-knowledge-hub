"""Exact-Q audit for arXiv:2612.03347 (Pavel V. Vladimirov):
SymDCT symbolic diffusion-tensor computation from atomic-scale jump kinetics:
exact master-equation probability conservation (zero column sums) and
symmetric jump-rate Laplacian positive semidefiniteness x^T L x = sum w_ij (x_i - x_j)^2 >= 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-site crystal jump network with symmetric jump rates w12, w23, w13 >= 0
    w12, w23, w13 = Fraction(3, 2), Fraction(5, 4), Fraction(2, 3)
    # Graph Laplacian L = [[w12+w13, -w12, -w13], [-w12, w12+w23, -w23], [-w13, -w23, w13+w23]]
    L = [
        [w12 + w13, -w12, -w13],
        [-w12, w12 + w23, -w23],
        [-w13, -w23, w13 + w23],
    ]
    # Exact probability conservation: every row & column sums to 0
    assert all(sum(row) == 0 for row in L)
    # Exact Dirichlet quadratic form identity x^T L x == w12*(x1-x2)^2 + w23*(x2-x3)^2 + w13*(x1-x3)^2 >= 0
    x = [Fraction(2), Fraction(-1, 2), Fraction(5, 3)]
    q_mat = sum(x[i] * sum(L[i][j] * x[j] for j in range(3)) for i in range(3))
    q_edge = w12 * (x[0] - x[1])**2 + w23 * (x[1] - x[2])**2 + w13 * (x[0] - x[2])**2
    assert q_mat == q_edge > 0
    checks.append(f"symdct_laplacian_q={q_mat},row_sums=0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SYMDCT_CRYSTAL_DIFFUSION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
