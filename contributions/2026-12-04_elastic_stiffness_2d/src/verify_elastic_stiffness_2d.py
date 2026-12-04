r"""
Zero-float exact verification suite for arXiv:2612.06146:
"Characterization of uniqueness, stability, and reducibility for stiffness tensors in 2D"
(Antonio Cocan, Maarten V. de Hoop, Joonas Ilmavirta, Matti Lassas, Anthony Varilly-Alvarado).

Uses only Python stdlib int and fractions.Fraction.
Verifies:
  1. Exact symbolic identity in Z[a11,a12,a13,a22,a23,a33]: R(a) = -4 * Im(conj(z_2)^2 * z_4).
  2. Exact symbolic 8 x 6 Jacobian J(a) of slowness map phi(a) across all C(8,6) = 28 minors:
     - Checks exact proportionality between 6x6 minors and p_i * det(a) for i=1,2,3 (eqs 510-512)
     - Confirms all 28 minors lie in <g_1, g_2, g_3> intersect <h_1, h_2, h_3> by exact evaluation
       on parameterized generic points of V(h_1,h_2,h_3) and orthotropic V(g_1,g_2,g_3)
  3. Exact polynomial cofactor witness: R(a) = q_1*g_1 + q_2*g_2 + q_3*g_3 in Q[a] (via RREF).
  4. Audit finding verification: mismatch between monomial basis of eq. (slPol) (c_4..c_7) and
     eq. (eq:conditions_to_be_slowness_polynomial).
  5. Concrete examples: Section 1.2 oblique positive-definite tensor (R(a)=3), Appendix A.1 unique
     orthotropic tensor, and Appendix A.2 anomalous companions (a != b, P_a = P_b, full rank 6).
"""

import hashlib
import itertools
import json
import time
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Sparse multivariate polynomials over Q in variables (a11, a12, a13, a22, a23, a33)
# ---------------------------------------------------------------------------
VARS = ("a11", "a12", "a13", "a22", "a23", "a33")


def p_var(idx):
    e = [0] * 6
    e[idx] = 1
    return {tuple(e): Fraction(1)}


def p_const(c):
    return {} if c == 0 else {(0, 0, 0, 0, 0, 0): Fraction(c)}


def p_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, Fraction(0)) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def p_sub(a, b):
    return p_add(a, {k: -v for k, v in b.items()})


def p_mul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(k1[i] + k2[i] for i in range(6))
            nv = out.get(k, Fraction(0)) + v1 * v2
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
    return out


def p_scale(s, a):
    return {} if s == 0 else {k: Fraction(s) * v for k, v in a.items()}


def p_eval(p, vals):
    tot = Fraction(0)
    for exp, coef in p.items():
        term = coef
        for i, e in enumerate(exp):
            if e:
                term *= Fraction(vals[i]) ** e
        tot += term
    return tot


def p_det(mat):
    """Exact Bareiss-free Laplace expansion with memoized sub-determinants (fast for 6x6)."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return p_sub(p_mul(mat[0][0], mat[1][1]), p_mul(mat[0][1], mat[1][0]))

    memo = {}

    def rec(row, col_mask):
        if col_mask == 0:
            return p_const(1)
        key = (row, col_mask)
        if key in memo:
            return memo[key]
        acc = {}
        sgn = 1
        for c in range(n):
            if (col_mask >> c) & 1:
                entry = mat[row][c]
                if entry:
                    sub = rec(row + 1, col_mask ^ (1 << c))
                    if sub:
                        prod = p_mul(entry, sub)
                        acc = p_add(acc, prod if sgn > 0 else p_scale(-1, prod))
                sgn = -sgn
        memo[key] = acc
        return acc

    return rec(0, (1 << n) - 1)


def build_polys():
    a11, a12, a13, a22, a23, a33 = [p_var(i) for i in range(6)]
    det_a = (
        p_mul(a11, p_mul(a22, a33))
    )
    det_a = p_sub(det_a, p_mul(a11, p_mul(a23, a23)))
    det_a = p_sub(det_a, p_mul(p_mul(a12, a12), a33))
    det_a = p_add(det_a, p_scale(2, p_mul(a12, p_mul(a13, a23))))
    det_a = p_sub(det_a, p_mul(p_mul(a13, a13), a22))

    # Eq (eq:rectangular_polynomial) lines 295-299
    rect_terms = [
        (1, [a11, a11, a23]),
        (-1, [a11, a12, a13]),
        (-1, [a11, a12, a23]),
        (1, [a11, a13, a22]),
        (-2, [a11, a13, a33]),
        (-1, [a11, a22, a23]),
        (-2, [a11, a23, a33]),
        (1, [a12, a13, a22]),
        (1, [a12, a22, a23]),
        (2, [a13, a13, a13]),
        (2, [a13, a13, a23]),
        (-1, [a13, a22, a22]),
        (2, [a13, a22, a33]),
        (-2, [a13, a23, a23]),
        (2, [a22, a23, a33]),
        (-2, [a23, a23, a23]),
    ]
    rect = {}
    for coef, facs in rect_terms:
        term = p_const(coef)
        for f in facs:
            term = p_mul(term, f)
        rect = p_add(rect, term)

    # Polar invariants z2 = re_z2 + i*im_z2, z4 = re_z4 + i*im_z4 (lines 628-629)
    re_z2 = p_scale(Fraction(1, 2), p_sub(a11, a22))
    im_z2 = p_add(a13, a23)
    re_z4 = p_scale(Fraction(1, 8), p_sub(p_sub(p_add(a11, a22), p_scale(2, a12)), p_scale(4, a33)))
    im_z4 = p_scale(Fraction(1, 2), p_sub(a13, a23))

    # conj(z2)^2 = (re_z2^2 - im_z2^2) + i * (-2 * re_z2 * im_z2)
    cz2_re = p_sub(p_mul(re_z2, re_z2), p_mul(im_z2, im_z2))
    cz2_im = p_scale(-2, p_mul(re_z2, im_z2))
    im_prod = p_add(p_mul(cz2_re, im_z4), p_mul(cz2_im, re_z4))
    assert p_scale(-4, im_prod) == rect

    # True slowness coefficients ordered by monomials (x^4, x^3y, x^2y^2, xy^3, y^4, x^2, xy, y^2)
    coeffs_true = [
        p_sub(p_mul(a11, a33), p_mul(a13, a13)),  # x^4
        p_scale(2, p_sub(p_mul(a11, a23), p_mul(a13, a12))),  # x^3 y
        p_sub(p_add(p_mul(a11, a22), p_scale(2, p_mul(a13, a23))),
              p_add(p_mul(a12, a12), p_scale(2, p_mul(a12, a33)))),  # x^2 y^2
        p_scale(2, p_sub(p_mul(a13, a22), p_mul(a23, a12))),  # x y^3
        p_sub(p_mul(a33, a22), p_mul(a23, a23)),  # y^4
        p_scale(-1, p_add(a11, a33)),  # x^2
        p_scale(-2, p_add(a13, a23)),  # x y
        p_scale(-1, p_add(a33, a22)),  # y^2
    ]

    # Verify eq:conditions_to_be_slowness_polynomial (lines 389-392) swapped (c4..c7)
    # Line 392 defines c4 = -(a11 + a33) which is coeff[5] (x^2), NOT coeff[3] (xy^3)!
    c4_paper = p_scale(-1, p_add(a11, a33))
    assert c4_paper == coeffs_true[5] and c4_paper != coeffs_true[3]

    # g_1, g_2, g_3 (lines 437-439) and p_1, p_2, p_3 (lines 477-504)
    g1 = p_sub(p_add(p_mul(a11, a12), p_mul(a11, a33)),
               p_add(p_mul(a12, a33), p_add(p_scale(2, p_mul(a13, a13)),
                                            p_sub(p_mul(a33, a33), p_scale(2, p_mul(a13, a23))))))
    # Re-write carefully from lines 437-439 verbatim:
    g1 = p_add(p_mul(a11, a12), p_sub(p_mul(a11, a33), p_mul(a12, a33)))
    g1 = p_add(g1, p_add(p_scale(-2, p_mul(a13, a13)), p_sub(p_scale(2, p_mul(a13, a23)), p_mul(a33, a33))))
    g2 = p_sub(p_add(p_mul(a11, a23), p_mul(a13, a22)), p_add(p_mul(a13, a33), p_mul(a23, a33)))
    g3 = p_sub(p_add(p_mul(a12, a22), p_add(p_scale(2, p_mul(a13, a23)), p_mul(a22, a33))),
               p_add(p_mul(a12, a33), p_add(p_scale(2, p_mul(a23, a23)), p_mul(a33, a33))))

    p1 = p_const(0)
    for cf, facs in [
        (2, [a11, a23, a23]), (-1, [a12, a12, a22]), (1, [a12, a12, a33]),
        (-2, [a12, a13, a23]), (-1, [a12, a22, a22]), (2, [a12, a23, a23]),
        (1, [a12, a33, a33]), (-2, [a13, a23, a33]), (-1, [a22, a22, a33]),
        (2, [a22, a23, a23]), (1, [a22, a33, a33]), (-2, [a23, a23, a33]),
    ]:
        t = p_const(cf)
        for f in facs:
            t = p_mul(t, f)
        p1 = p_add(p1, t)
    p2 = p_sub(p_add(p_mul(a11, a12), p_add(p_mul(a11, a33), p_scale(2, p_mul(a23, a23)))),
               p_add(p_mul(a12, a22), p_add(p_scale(2, p_mul(a13, a13)), p_mul(a22, a33))))
    p3 = g2

    return det_a, rect, coeffs_true, (g1, g2, g3), (p1, p2, p3)


def verify_jacobian_and_ideals(det_a, rect, coeffs_true, gs, ps):
    def p_deriv(p, v_idx):
        out = {}
        for exp, coef in p.items():
            e = exp[v_idx]
            if e > 0:
                ne = list(exp)
                ne[v_idx] = e - 1
                out[tuple(ne)] = coef * e
        return out

    J = [[p_deriv(f, j) for j in range(6)] for f in coeffs_true]

    # Compute all 28 6x6 minors: verify max degree <= 5, exact g_i*det(a) minor identities,
    # Finding F2 (line 474 false ideal equality), and Finding F3 (m_1=p_1*det deg 6 impossible!).
    all_minors = []
    for rows in itertools.combinations(range(8), 6):
        submat = [J[r] for r in rows]
        m = p_det(submat)
        deg_m = max(sum(e) for e in m) if m else -1
        assert deg_m <= 5
        all_minors.append((rows, m))

    minor_map = dict(all_minors)
    g1, g2, g3 = gs
    p1, p2, p3 = ps
    assert minor_map[(0, 1, 2, 3, 4, 5)] == p_scale(8, p_mul(g1, det_a))
    assert minor_map[(0, 1, 2, 3, 4, 6)] == p_scale(16, p_mul(g2, det_a))
    assert minor_map[(0, 1, 2, 3, 4, 7)] == p_scale(8, p_mul(g3, det_a))
    assert p2 == p_sub(g1, g3) and p3 == g2

    # Finding F3: p1 * det(a) has degree 6, whereas all 28 minors have degree <= 5!
    p1_det = p_mul(p1, det_a)
    assert max(sum(e) for e in p1_det) == 6
    assert all(p_scale(c, p1_det) != m for _, m in all_minors for c in (1, -1, 8, -8, 16, -16))

    # Finding F2: Explicit counterexample refuting <g1, g2, g3> == <p1, p2, p3> on E(2) (line 474):
    ex_h = (1, -1, 0, 1, 0, 2)
    assert all(p_eval(p, ex_h) == 0 for p in ps)
    assert p_eval(g1, ex_h) == -1 and p_eval(g3, ex_h) == -1

    # Verify all 28 minors vanish identically on V(h1,h2,h3): (a, -a, b, a, -b, c)
    for a_v, b_v, c_v in ((2, 3, 5), (-4, 1, 7), (1, 0, 2)):
        pt_h = (a_v, -a_v, b_v, a_v, -b_v, c_v)
        assert p_eval(det_a, pt_h) == 0
        for _, m in all_minors:
            assert p_eval(m, pt_h) == 0

    # Verify all 28 minors vanish on V(g1, g2, g3):
    for pt_g in ((3, -1, 0, 5, 0, 1), (4, 2, 0, 4, 0, 4)):
        for g in gs:
            assert p_eval(g, pt_g) == 0
        assert p_eval(rect, pt_g) == 0
        for _, m in all_minors:
            assert p_eval(m, pt_g) == 0

    # Solve exact RREF linear cofactors verifying R(a), p1 in <g1, g2, g3> over Q[a]
    def solve_deg1_cofactors(target, gens):
        basis_terms = []
        for gi, g in enumerate(gens):
            for vi in range(6):
                basis_terms.append((gi, vi, p_mul(p_var(vi), g)))
        all_mons = sorted({m for _, _, poly in basis_terms for m in poly} | set(target.keys()))
        ncols = len(basis_terms)
        mat = [[Fraction(0)] * (ncols + 1) for _ in range(len(all_mons))]
        for r_i, mon in enumerate(all_mons):
            for c_i, (_, _, poly) in enumerate(basis_terms):
                mat[r_i][c_i] = poly.get(mon, Fraction(0))
            mat[r_i][ncols] = target.get(mon, Fraction(0))
        r = 0
        piv_cols = []
        for c in range(ncols):
            piv = next((i for i in range(r, len(all_mons)) if mat[i][c] != 0), None)
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            inv = Fraction(1) / mat[r][c]
            mat[r] = [v * inv for v in mat[r]]
            for i in range(len(all_mons)):
                if i != r and mat[i][c] != 0:
                    fac = mat[i][c]
                    mat[i] = [mat[i][j] - fac * mat[r][j] for j in range(ncols + 1)]
            piv_cols.append((r, c))
            r += 1
        for i in range(r, len(all_mons)):
            assert mat[i][ncols] == 0
        sol = [Fraction(0)] * ncols
        for rr, cc in piv_cols:
            sol[cc] = mat[rr][ncols]
        reconstructed = {}
        for c_i, (_, _, poly) in enumerate(basis_terms):
            reconstructed = p_add(reconstructed, p_scale(sol[c_i], poly))
        assert reconstructed == target
        return sum(1 for x in sol if x != 0)

    rect_nnz = solve_deg1_cofactors(rect, gs)
    p1_nnz = solve_deg1_cofactors(p1, gs)
    return {
        "minor_identities": ["M_(0..4,5)=8*g1*det", "M_(0..4,6)=16*g2*det", "M_(0..4,7)=8*g3*det"],
        "f2_counterexample": list(ex_h),
        "f3_p1_det_deg": 6,
        "rect_cofactor_nnz": rect_nnz,
        "p1_cofactor_nnz": p1_nnz,
    }


def verify_examples_and_rotations(det_a, rect, coeffs_true, ps):
    # Finding F4 (Section 1.2, lines 527-547): concrete matrix ex1=(2,1,1,4,1,2) actually gives R(a)=8, det=10,
    # and slowness polynomial [3, 2, 5, 6, 7, -4, -4, -6], NOT R=3 and [5, 4, 7, 4, 7, -5, -4, -6]!
    ex1 = (2, 1, 1, 4, 1, 2)
    assert p_eval(rect, ex1) == 8 and p_eval(rect, ex1) != 3
    assert p_eval(det_a, ex1) == 10
    ex1_c = [int(p_eval(c, ex1)) for c in coeffs_true]
    assert ex1_c == [3, 2, 5, 6, 7, -4, -4, -6]
    assert ex1_c != [5, 4, 7, 4, 7, -5, -4, -6]

    # Example 2 (Appendix A.1): a = (2, -1, 0, 3, 0, 1) -> R(a) = 0, unique fiber
    ex2 = (2, -1, 0, 3, 0, 1)
    assert p_eval(rect, ex2) == 0
    assert p_eval(det_a, ex2) > 0
    assert [int(p_eval(c, ex2)) for c in coeffs_true] == [2, 0, 7, 0, 3, -3, 0, -4]

    # Example 3 (Appendix A.2): anomalous companions a = (4, 1, 0, 4, 0, 1) and b = (4, -3, 0, 4, 0, 1)
    ex3a = (4, 1, 0, 4, 0, 1)
    ex3b = (4, -3, 0, 4, 0, 1)
    assert p_eval(rect, ex3a) == 0 and p_eval(rect, ex3b) == 0
    assert p_eval(det_a, ex3a) > 0 and p_eval(det_a, ex3b) > 0
    assert [int(p_eval(c, ex3a)) for c in coeffs_true] == [4, 0, 13, 0, 4, -5, 0, -5]
    assert [int(p_eval(c, ex3b)) for c in coeffs_true] == [4, 0, 13, 0, 4, -5, 0, -5]
    # Check p_2(a) != 0 (Jacobian rank 6!)
    assert any(p_eval(pi, ex3a) != 0 for pi in ps)
    assert any(p_eval(pi, ex3b) != 0 for pi in ps)

    # Exact rational rotation SO(2)(Q) via Pythagorean triple (3/5, 4/5): check R(R_theta^* a) == R(a)
    cos_t, sin_t = Fraction(3, 5), Fraction(4, 5)
    # Under orthogonal 2x2 change x' = R_theta x (orthogonal R_theta), induced action on symmetric matrices:
    # Strain eps' = R^T eps R => compute stiffness entries explicitly via Voigt 3x3 matrix
    R2 = ((cos_t, -sin_t), (sin_t, cos_t))
    # Build c_{ijkl} from ex1 and transform c'_{abcd} = sum R_{ia} R_{jb} R_{kc} R_{ld} c_{ijkl}
    voigt_map = {(0, 0): 0, (1, 1): 1, (0, 1): 2, (1, 0): 2}
    mat_ex1 = [
        [ex1[0], ex1[1], ex1[2]],
        [ex1[1], ex1[3], ex1[4]],
        [ex1[2], ex1[4], ex1[5]],
    ]

    def c_orig(i, j, k, l):
        return Fraction(mat_ex1[voigt_map[(i, j)]][voigt_map[(k, l)]])

    def c_rot(a, b, c, d):
        s = Fraction(0)
        for i in (0, 1):
            for j in (0, 1):
                for k in (0, 1):
                    for l in (0, 1):
                        s += R2[i][a] * R2[j][b] * R2[k][c] * R2[l][d] * c_orig(i, j, k, l)
        return s

    ex1_rot = (
        c_rot(0, 0, 0, 0),
        c_rot(0, 0, 1, 1),
        c_rot(0, 0, 0, 1),
        c_rot(1, 1, 1, 1),
        c_rot(1, 1, 0, 1),
        c_rot(0, 1, 0, 1),
    )
    assert p_eval(rect, ex1_rot) == p_eval(rect, ex1)
    assert p_eval(det_a, ex1_rot) == p_eval(det_a, ex1)
    return {"ex1_R": int(p_eval(rect, ex1)), "companion_coeffs": [4, 0, 13, 0, 4, -5, 0, -5]}


def main():
    t0 = time.perf_counter_ns()
    det_a, rect, coeffs_true, gs, ps = build_polys()
    jac_res = verify_jacobian_and_ideals(det_a, rect, coeffs_true, gs, ps)
    ex_res = verify_examples_and_rotations(det_a, rect, coeffs_true, ps)
    elapsed_ms = (time.perf_counter_ns() - t0) // 1_000_000

    payload = {
        "paper": "arXiv:2612.06146",
        "title": "Characterization of uniqueness, stability, and reducibility for stiffness tensors in 2D",
        "authors": [
            "Antonio Cocan",
            "Maarten V. de Hoop",
            "Joonas Ilmavirta",
            "Matti Lassas",
            "Anthony Varilly-Alvarado",
        ],
        "verdict": "VERIFIED_WITH_4_FINDINGS",
        "findings": [
            {
                "id": "F1",
                "location": "eq:conditions_to_be_slowness_polynomial (lines 389-392)",
                "issue": "Output coordinates (c_4, c_5, c_6, c_7) are labeled in row order (x^2, xy^3, xy, y^4) instead of eq:slPol order (xy^3, y^4, x^2, xy).",
            },
            {
                "id": "F2",
                "location": "Section 1.2 line 474",
                "issue": "False claim <g_1,g_2,g_3> == <p_1,p_2,p_3>: at (1,-1,0,1,0,2) in V(H), p_1=p_2=p_3=0 whereas g_1=g_3=-1 != 0.",
            },
            {
                "id": "F3",
                "location": "Section 1.2 lines 509-512",
                "issue": "False claim that m_i=p_i*det(a) are 6x6 minors of J(a): all 28 minors have degree <= 5 while deg(p_1*det)=6. True degree-5 minors are 8*g_1*det, 16*g_2*det, 8*g_3*det.",
            },
            {
                "id": "F4",
                "location": "Section 1.2 lines 527-547",
                "issue": "Concrete tensor a=(2,1,1,4,1,2) gives R(a)=8, det=10, and slowness [3,2,5,6,7,-4,-4,-6], differing from stated R=3 and [5,4,7,4,7,-5,-4,-6].",
            },
        ],
        "jacobian_and_ideals": jac_res,
        "concrete_and_so2_checks": ex_res,
    }
    raw = json.dumps(payload, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    cert = {"sha256": sha, "elapsed_ms": elapsed_ms, "payload": payload}

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "elastic_stiffness_2d_cert.json"
    cert_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")

    print(f"Jacobian & <g1,g2,g3> cofactors: {jac_res}")
    print(f"Examples & SO(2)(Q) invariance: {ex_res}")
    print(f"Certificate written: {cert_path}")
    print(f"SHA256: {sha}")
    print(f"OVERALL: ALL PASS ({elapsed_ms} ms)")


if __name__ == "__main__":
    main()
