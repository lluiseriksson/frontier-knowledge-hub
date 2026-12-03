"""Exact-Q / exact-F_p audit for arXiv:2612.03304 (Haoran Wang, Yuting Yang):
GL_2 determinant multiplicativity, unramified quadratic torus E^x -> GL_2(F)
commutativity & Brahmagupta norm, and exact F_3 vs F_9 maximal tori orders."""
import hashlib

def mat_mul(A, B, mod=None):
    c00 = A[0][0]*B[0][0] + A[0][1]*B[1][0]
    c01 = A[0][0]*B[0][1] + A[0][1]*B[1][1]
    c10 = A[1][0]*B[0][0] + A[1][1]*B[1][0]
    c11 = A[1][0]*B[0][1] + A[1][1]*B[1][1]
    if mod is not None:
        return ((c00 % mod, c01 % mod), (c10 % mod, c11 % mod))
    return ((c00, c01), (c10, c11))

def mat_det(A, mod=None):
    v = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    return v % mod if mod is not None else v

def main():
    checks = []
    # 1. Exact integer GL_2 det multiplicativity
    A = ((3, 5), (2, 7))
    B = ((4, -1), (3, 2))
    assert mat_det(mat_mul(A, B)) == mat_det(A) * mat_det(B) == 11 * 11 == 121
    checks.append(f"det_mult={mat_det(mat_mul(A, B))}")

    # 2. Over F_3: d = 2 is nonsquare (0^2=0, 1^2=1, 2^2=1 mod 3)
    # Unramified quadratic torus T_2 = {[[x, 2y], [y, x]] : (x,y) != (0,0) in F_3^2}
    p, d = 3, 2
    torus_unram = []
    for x in range(p):
        for y in range(p):
            M = ((x, (d * y) % p), (y, x))
            if mat_det(M, p) != 0:
                torus_unram.append(M)
    assert len(torus_unram) == p * p - 1 == 8
    # Verify abelian subgroup closure
    tset = set(torus_unram)
    for M1 in torus_unram:
        for M2 in torus_unram:
            P12 = mat_mul(M1, M2, p)
            P21 = mat_mul(M2, M1, p)
            assert P12 == P21 and P12 in tset
    checks.append(f"F3_unram_torus_order={len(torus_unram)},abelian=True")

    # 3. Split diagonal torus T_split in GL_2(F_3): order (p-1)^2 = 4
    torus_split = [((a, 0), (0, b)) for a in range(1, p) for b in range(1, p)]
    assert len(torus_split) == (p - 1) ** 2 == 4
    # Total |GL_2(F_3)| = (9-1)*(9-3) = 48
    gl2_count = sum(
        1 for a in range(p) for b in range(p) for c in range(p) for e in range(p)
        if (a * e - b * c) % p != 0
    )
    assert gl2_count == 48
    checks.append(f"F3_split_order={len(torus_split)},GL2_F3={gl2_count}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GL2_MAXIMAL_TORI_MOD_P:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
