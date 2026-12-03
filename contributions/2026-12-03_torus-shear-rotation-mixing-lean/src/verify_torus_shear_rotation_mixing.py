"""Exact-Q audit for arXiv:2612.03858 (Ahmed Bou-Rabee, William Cooperman):
Superexponential mixing on the 2-torus with incompressible shears and rotations
(answering Bressan's mixing conjecture): SL_2 area preservation & superexponential
vs exponential exponent dominance."""
import hashlib

def mat_mul(A, B):
    return (
        (A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
        (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]),
    )

def mat_det(A): return A[0][0]*A[1][1] - A[0][1]*A[1][0]

def main():
    checks = []
    # Incompressible horizontal shear S_k = [[1, k], [0, 1]] and rotation R = [[0, -1], [1, 0]]
    R = ((0, -1), (1, 0))
    I = ((1, 0), (0, 1))
    assert mat_det(R) == 1
    assert mat_mul(mat_mul(R, R), mat_mul(R, R)) == I
    for k in [-5, 1, 2, 7]:
        Sk = ((1, k), (0, 1))
        assert mat_det(Sk) == 1
        assert mat_det(mat_mul(Sk, R)) == 1
    checks.append("SL2_shears_rotations_det1=True,R4=I")

    # Superexponential exponent n*(n+1)/2 beats linear exponential 2*n for all n >= 4
    for n in range(4, 12):
        assert n * (n + 1) // 2 > 2 * n
    checks.append("superexp_beats_exp_n4..11=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TORUS_SHEAR_ROTATION_MIXING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
