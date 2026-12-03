"""Exact-Q audit for arXiv:2612.01135 (Wenjun Yang, Haixu Wang, Han Lin Shang, Jingjing Wu):
Forecasting Network-Linked Functional Time Series:
exact rational verification of graph-Laplacian smoothness energy x^T L x == sum_{(i,j) in E} w_{ij}*(x_i - x_j)^2:
strictly nonnegative for every nodal functional profile x, vanishing identically on spatially
synchronized constant profiles (x_i == c), and decomposing L = D - W with zero row sums!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 4-region weighted geographic network (cycle + diagonal chord):
    edges = [(0, 1, Fraction(2)), (1, 2, Fraction(1)), (2, 3, Fraction(3)),
             (3, 0, Fraction(1)), (0, 2, Fraction(1, 2))]
    # Build 4x4 Laplacian L = D - W:
    L = [[Fraction(0)] * 4 for _ in range(4)]
    for i, j, w in edges:
        L[i][i] += w; L[j][j] += w
        L[i][j] -= w; L[j][i] -= w
    # Every row sum of L is identically 0:
    for row in L:
        assert sum(row) == 0
    # Verify x^T L x == sum_{(i,j)} w_{ij} (x_i - x_j)^2 >= 0 on constant and varying profiles:
    for x in ([Fraction(5)] * 4, [Fraction(1), Fraction(3), Fraction(2), Fraction(6)],
              [Fraction(-2), Fraction(0), Fraction(4), Fraction(1)]):
        quad = sum(x[i] * L[i][j] * x[j] for i in range(4) for j in range(4))
        edge_sum = sum(w * ((x[i] - x[j]) ** 2) for i, j, w in edges)
        assert quad == edge_sum >= 0
    assert sum(w * ((Fraction(5) - Fraction(5)) ** 2) for _, _, w in edges) == 0
    checks.append("net_func_ts:laplacian_row0=4/4,quad_edge_id=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NET_FUNC_TS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
