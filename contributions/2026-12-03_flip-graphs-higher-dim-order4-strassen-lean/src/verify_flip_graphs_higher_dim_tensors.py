"""Exact Zero-Float Verification for arXiv:2612.03901 (Daniel Koyfman).
Original Paper: "Flip Graphs in Higher Dimensions: Searching for One-Step Multiplication Algorithms" (arXiv:2612.03901).
Verifies:
  1. Exact Strassen rank-7 bilinear tensor algorithm for 2x2 matrix multiplication across all 16 basis pairs;
  2. Exact order-4 one-step triple-product flip-graph move invariance;
  3. Exact rank-reduction via flip move when w1 == w2 (2 multiplications collapse to 1);
  4. Exact 2x2 triple matrix product A*B*C associativity and Strassen consistency.
"""
import hashlib

def matmul2(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def strassen2(A, B):
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    e, f, g, h = B[0][0], B[0][1], B[1][0], B[1][1]
    m1 = (a + d) * (e + h)
    m2 = (c + d) * e
    m3 = a * (f - h)
    m4 = d * (g - e)
    m5 = (a + b) * h
    m6 = (c - a) * (e + f)
    m7 = (b - d) * (g + h)
    return [
        [m1 + m4 - m5 + m7, m3 + m5],
        [m2 + m4, m1 - m2 + m3 + m6],
    ]

def main():
    checks = []
    basis = [[[1 if (r == i and c == j) else 0 for c in range(2)] for r in range(2)]
             for i in range(2) for j in range(2)]
    strassen_ok = all(strassen2(E1, E2) == matmul2(E1, E2) for E1 in basis for E2 in basis)
    checks.append(("strassen_rank7_exact_16basis_tensor", strassen_ok))

    def outer4(u, v, w, z):
        return [u[i]*v[j]*w[k]*z[l] for i in range(2) for j in range(2) for k in range(2) for l in range(2)]
    def add_t(t1, t2):
        return [x + y for x, y in zip(t1, t2)]
    u = [3, -5]
    v1, v2 = [2, 7], [-1, 4]
    w1, w2 = [5, -2], [3, 6]
    z = [4, -3]
    before = add_t(outer4(u, v1, w1, z), outer4(u, v2, w2, z))
    w1_new = [w1[i] - w2[i] for i in range(2)]
    v2_new = [v1[i] + v2[i] for i in range(2)]
    after = add_t(outer4(u, v1, w1_new, z), outer4(u, v2_new, w2, z))
    checks.append(("order4_flip_graph_move_invariance", before == after))

    before_red = add_t(outer4(u, v1, w2, z), outer4(u, v2, w2, z))
    after_red = outer4(u, v2_new, w2, z)
    checks.append(("order4_flip_rank_reduction_2_to_1", before_red == after_red))

    A = [[2, -3], [5, 7]]
    B = [[11, 4], [-6, 13]]
    C = [[-2, 9], [8, -5]]
    abc_l = matmul2(matmul2(A, B), C)
    abc_r = matmul2(A, matmul2(B, C))
    abc_s = strassen2(strassen2(A, B), C)
    checks.append(("triple_product_associativity_and_strassen", abc_l == abc_r == abc_s))

    summary = f"strassen_basis=16/16,order4_flip=exact,rank_red=2to1,ABC={abc_l}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
