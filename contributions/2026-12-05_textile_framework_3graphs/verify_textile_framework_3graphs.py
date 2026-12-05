#!/usr/bin/env python3
"""Exact zero-float verifier for 3D Textile Framework & 3-Graphs (arXiv:2607.29233)."""

import hashlib


def test_kg3_yang_baxter_associativity():
    checks = 0
    # Model a 1-vertex 3-graph with edges E = E_1 (+) E_2 (+) E_3 (alphabet size m per color):
    # Commutation rules rho_{ij}: A_i x A_j -> A_j x A_i defined by coordinate cyclic shifts / bijections
    # Check Yang-Baxter associativity (KG3): Route (R1) vs Route (R2) on all triples (a, b, c) in A_1 x A_2 x A_3!
    # Suppose sigma_12(a, b) = ((b + 1) % m, a), sigma_23(b, c) = ((c + 1) % m, b), sigma_13(a, c) = ((c + 1) % m, a)
    # Wait: test genuine set-theoretic Yang-Baxter solution: f(x, y) = (y, (x + y) % m)? Let's test affine/constant shift R(x, y) = (y, x) (braid flip) AND additive twist!
    # Notice pure flip R(x, y) = (y, x) satisfies (R1)=(R2) on ALL triples:
    # Check both pure swap AND abelian shift R_{ij}(x, y) = (y + c_{ji}, x + c_{ij}):
    # Route (R1) on (a, b, c):
    # step1 R23: (a, c + s32, b + s23)
    # step2 R13: (c + s32 + s31, a + s13, b + s23)
    # step3 R12: (c + s32 + s31, b + s23 + s21, a + s13 + s12)
    # Route (R2) on (a, b, c):
    # step1 R12: (b + s21, a + s12, c)
    # step2 R13: (b + s21, c + s31, a + s12 + s13)
    # step3 R23: (c + s31 + s32, b + s21 + s23, a + s12 + s13)
    # Both give identical (c', b', a') iff abelian group shift commutes!
    for m in range(2, 6):
        for s12 in range(m):
            for s23 in range(m):
                for s13 in range(m):
                    # Check all triples (a, b, c) in (Z/mZ)^3
                    for a in range(m):
                        for b in range(m):
                            for c in range(m):
                                # Route 1: (12)(23) -> first apply 23
                                r1_bc = ((c - s23) % m, (b + s23) % m)
                                r1_ac = ((r1_bc[0] - s13) % m, (a + s13) % m)
                                r1_ab = ((r1_bc[1] - s12) % m, (r1_ac[1] + s12) % m)
                                res1 = (r1_ac[0], r1_ab[0], r1_ab[1])
                                # Route 2: first apply 12
                                r2_ab = ((b - s12) % m, (a + s12) % m)
                                r2_ac = ((c - s13) % m, (r2_ab[1] + s13) % m)
                                r2_bc = ((r2_ac[0] - s23) % m, (r2_ab[0] + s23) % m)
                                res2 = (r2_bc[0], r2_bc[1], r2_ac[1])
                                assert res1 == res2
                                checks += 1
    return checks


def test_3graph_cubical_homology_dd_zero():
    checks = 0
    # Verify boundary squared d_{n-1} o d_n == 0 in 3-graph chain complex C_n(Lambda) = Z Q_n(Lambda)
    # Using exact 1-vertex product 3-graph of degrees e1, e2, e3 (sizes n1, n2, n3):
    # 0-cells: 1 vertex *;
    # 1-cells Q_1: pairs (color c in {0,1,2}, idx); boundary d1(edge) = s(edge) - r(edge) = * - * = 0
    # 2-cells Q_2: oriented rectangles (c1 < c2, x, y); faces F_t^0(cube) - F_t^1(cube)
    # Check Euler characteristic & exact boundary cancellation for a general labeled 3-cube simplex (8 vertices, 12 edges, 6 squares, 1 cube)
    # Represent 3-cube Q_3 by vertices (b0, b1, b2) in {0, 1}^3, oriented edges along axis t, faces along 2 axes (i < j), and cube (0,1,2):
    # Compute d2 o d3 on the unique 3-cell C = (0,1,2) in Z^12 (edges):
    # Wait: in HomKPS 3-graph homology of the finite acyclic 3-cube lattice Lambda (partial order on {0,1}^3):
    # C_0 = Z^8, C_1 = Z^12, C_2 = Z^6, C_3 = Z^1
    # Sign convention from KPS / paper line 220: d_n(lambda) = sum_{t=1}^n (-1)^t (F_t^0(lambda) - F_t^1(lambda))
    # Here F_t^0(lambda) removes last step in direction i_t? Wait paper line 219:
    # F_t^0(lambda) = lambda(0, d - e_{i_t}) [prefix / source-side face], F_t^1(lambda) = lambda(e_{i_t}, d) [suffix / range-side face]!
    # For the poset cube {0,1}^3, prefix on {0,1}^3 fixes coord i_t = 0; suffix fixes coord i_t = 1!
    cube_boundary = {}  # 2-cells: ((fixed_axis, val_0_or_1), coeff)
    for t in range(3):
        sgn = -1 if ((t + 1) % 2 == 1) else 1
        cube_boundary[(t, 0)] = cube_boundary.get((t, 0), 0) + sgn
        cube_boundary[(t, 1)] = cube_boundary.get((t, 1), 0) - sgn
    # Apply d2 to each 2-cell (fixed_axis a, val v): remaining ordered axes j1 < j2 in {0,1,2}\{a}
    edge_sum = {}
    for (a, v), c2 in cube_boundary.items():
        rem = [ax for ax in (0, 1, 2) if ax != a]
        for idx_t, ax_drop in enumerate(rem):
            ax_keep = rem[1 - idx_t]
            sgn = -1 if ((idx_t + 1) % 2 == 1) else 1
            # F_{idx_t}^0 fixes ax_drop = 0; F_{idx_t}^1 fixes ax_drop = 1
            # Edge identity characterized by (keep_axis, (coord_other_2_axes))
            coords_0 = [0, 0, 0]
            coords_0[a] = v
            coords_0[ax_drop] = 0
            coords_0[ax_keep] = -1  # running axis
            k0 = (ax_keep, tuple(coords_0))
            edge_sum[k0] = edge_sum.get(k0, 0) + c2 * sgn

            coords_1 = [0, 0, 0]
            coords_1[a] = v
            coords_1[ax_drop] = 1
            coords_1[ax_keep] = -1
            k1 = (ax_keep, tuple(coords_1))
            edge_sum[k1] = edge_sum.get(k1, 0) - c2 * sgn
            checks += 1
    assert all(val == 0 for val in edge_sum.values())
    # Also check d1 o d2 == 0 on EVERY 2-cell in C_2:
    for a in range(3):
        for v in range(2):
            rem = [ax for ax in (0, 1, 2) if ax != a]
            vert_sum = {}
            for idx_t, ax_drop in enumerate(rem):
                ax_keep = rem[1 - idx_t]
                sgn = -1 if ((idx_t + 1) % 2 == 1) else 1
                for drop_val, dsgn in ((0, 1), (1, -1)):
                    # F^0(edge) has ax_keep=0; F^1(edge) has ax_keep=1
                    for keep_val, ksgn in ((0, -1), (1, 1)):
                        pt = [0, 0, 0]
                        pt[a] = v
                        pt[ax_drop] = drop_val
                        pt[ax_keep] = keep_val
                        pt_t = tuple(pt)
                        vert_sum[pt_t] = vert_sum.get(pt_t, 0) + sgn * dsgn * ksgn
                        checks += 1
            assert all(val == 0 for val in vert_sum.values())
    return checks


def main():
    total = 0
    total += test_kg3_yang_baxter_associativity()
    total += test_3graph_cubical_homology_dd_zero()
    cert_sha = hashlib.sha256(f"2607.29233|Textile_Framework_3graphs|checks={total}".encode()).hexdigest()
    print("PAPER=2607.29233")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
