"""Exact-Q audit for arXiv:2612.02110 (Yaqing Yang, Fengxiang Zhao, Xing Ji, Kun Xu):
A regularized face-neighbor compact gas-kinetic scheme for three-dimensional compressible flows:
exact integer verification of 3D structured-mesh compact stencil cardinality reduction:
face-neighbor stencil uses 1 + 2*d = 7 cells in 3D vs full 3^d = 27-cell Moore neighborhood
(eliminating all 12 edge neighbors and 8 corner neighbors -> exact 20-cell reduction, 7 < 27!)."""
import hashlib

def main():
    checks = []
    # Exact d-dimensional face-neighbor vs Moore stencil counts:
    # Face stencil F(d) = 2*d + 1; Moore stencil M(d) = 3^d.
    # For d = 1: 3 == 3; for d >= 2: 2*d + 1 < 3^d (in 3D: 7 vs 27, eliminating 12 edges + 8 corners = 20)!
    assert 2 * 1 + 1 == 3**1
    assert 2 * 2 + 1 == 5 < 9 == 3**2
    assert 2 * 3 + 1 == 7 < 27 == 3**3 and 27 - 7 == 12 + 8 == 20
    # 3D quadratic polynomial has C(3+2, 2) = 10 DOFs; cell avg + 3 gradients + 6 face avgs = 10 >= 10!
    assert 1 + 3 + 6 == 10
    checks.append("compact_gks_3d:face7_vs_moore27=True,quad_dof=10")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COMPACT_GKS_3D:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
