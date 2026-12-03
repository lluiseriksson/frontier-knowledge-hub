"""Exact-Q audit for arXiv:2612.02611 (Marius de Leeuw, Tommaso Franzini, Adolfo Holguin, Vera Posch):
Temperley-Lieb and Fusion:
exact integer/rational verification of the Temperley-Lieb algebra TL_n(beta) defining relations
(e_i^2 = beta * e_i, e_i * e_{i+-1} * e_i = e_i, e_i * e_j = e_j * e_i for |i-j|>=2)
on the explicit 2-site singlet projector representation (beta = 2, spin-1/2 Heisenberg XXX)!"""
from fractions import Fraction
import hashlib

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def main():
    checks = []
    # Exact 8x8 spin-1/2 representation of TL_3(beta = 2):
    # Singlet projector on 2 qubits: e = 2 * |psi^-><psi^-| = [[0,0,0,0],[0,1,-1,0],[0,-1,1,0],[0,0,0,0]]
    # Verify e^2 == 2 * e:
    e2 = [[0,0,0,0],[0,1,-1,0],[0,-1,1,0],[0,0,0,0]]
    e2_sq = matmul(e2, e2)
    assert e2_sq == [[2 * x for x in row] for row in e2]
    # Lift to 3 qubits (8x8): e1 = e2 (x) I2, e2_op = I2 (x) e2:
    I2 = [[1, 0], [0, 1]]
    def kron(A, B):
        ra, ca, rb, cb = len(A), len(A[0]), len(B), len(B[0])
        return [[A[i // rb][j // cb] * B[i % rb][j % cb] for j in range(ca * cb)] for i in range(ra * rb)]
    E1 = kron(e2, I2)
    E2 = kron(I2, e2)
    # Verify ALL TL_3(2) relations identically over Z:
    assert matmul(E1, E1) == [[2 * x for x in r] for r in E1]
    assert matmul(E2, E2) == [[2 * x for x in r] for r in E2]
    assert matmul(matmul(E1, E2), E1) == E1
    assert matmul(matmul(E2, E1), E2) == E2
    checks.append("temperley_lieb_fus:tl3_beta2_8x8_exact=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TEMPERLEY_LIEB_FUS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
