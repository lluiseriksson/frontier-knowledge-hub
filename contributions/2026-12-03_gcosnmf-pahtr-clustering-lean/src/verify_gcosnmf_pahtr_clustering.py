"""Exact-Q audit for arXiv:2612.03995 (Weifeng Yang):
Graph-regularized cardinality-constrained orthogonal semi-NMF (GCOSNMF):
optimal l0 hard-thresholding projection & graph-Laplacian orthogonality scale control."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact l0 hard-thresholding optimality on 3D vector v = (3/2, -5/2, 1):
    # Best 1-sparse projection retains index 1 (-5/2) with residual err = 9/4 + 1 = 13/4
    v = [Fraction(3, 2), Fraction(-5, 2), Fraction(1)]
    errs = [sum(v[j]**2 for j in range(3) if j != i) for i in range(3)]
    assert errs == [Fraction(29, 4), Fraction(13, 4), Fraction(17, 2)]
    assert errs[1] == min(errs)
    checks.append(f"hard_thresh_1sparse_err={errs[1]}")

    # 2. Graph Laplacian quadratic form Tr(H^T L H) = sum w_ij (h_i - h_j)^2 >= 0
    # Rescaling H -> c*H scales Tr(H^T L H) by c^2 (hence orthogonality H^T H = I prevents collapse!)
    w = Fraction(3, 2)
    h1, h2 = Fraction(4, 5), Fraction(1, 5)
    reg1 = w * (h1 - h2) ** 2
    c = Fraction(1, 2)
    reg_scaled = w * (c * h1 - c * h2) ** 2
    assert reg_scaled == c**2 * reg1 == Fraction(27, 200) < reg1
    checks.append(f"laplacian_reg={reg1},scaled_c1_2={reg_scaled}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GCOSNMF_PAHTR_CLUSTERING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
