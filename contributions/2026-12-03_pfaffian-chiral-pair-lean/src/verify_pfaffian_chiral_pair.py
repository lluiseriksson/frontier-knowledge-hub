"""Exact-Q audit for arXiv:2612.03288 (Leonard Paul Bleiziffer, Lei Wang, Tao Shi):
Self-Binding and Chiral Pairing in Microwave-Shielded Fermionic Polar Molecules:
exact integer verification of the 4x4 skew-symmetric Pfaffian identity Pf(A)^2 == det(A)
underlying compact Pfaffian-Jastrow fermionic neural quantum states (automatically enforcing
Pauli antisymmetry psi(..., r_i, ..., r_j, ...) == -psi(..., r_j, ..., r_i, ...) for every swap!)."""
import hashlib

def pf4(a12, a13, a14, a23, a24, a34):
    return a12 * a34 - a13 * a24 + a14 * a23

def det4(M):
    # Exact bare integer 4x4 determinant via Laplace expansion along row 0:
    def det3(A):
        return (A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
                - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
                + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0]))
    total = 0
    for c in range(4):
        sub = [[M[r][j] for j in range(4) if j != c] for r in range(1, 4)]
        total += ((-1)**c) * M[0][c] * det3(sub)
    return total

def main():
    checks = []
    # Exact Cayley identity Pf(A)^2 == det(A) on 4x4 skew-symmetric pairing matrices A:
    samples = [(1, 2, 3, 4, 5, 6), (2, -1, 3, 5, -2, 4), (0, 3, -2, 1, 4, -5)]
    for a12, a13, a14, a23, a24, a34 in samples:
        M = [
            [0, a12, a13, a14],
            [-a12, 0, a23, a24],
            [-a13, -a23, 0, a34],
            [-a14, -a24, -a34, 0],
        ]
        p = pf4(a12, a13, a14, a23, a24, a34)
        assert p * p == det4(M)
        # Swap fermions 0 <-> 1 (rows/cols 0,1): Pfaffian negates exact sign!
        # New upper entries: (-a12, a23, a24, a13, a14, a34):
        p_swap = pf4(-a12, a23, a24, a13, a14, a34)
        assert p_swap == -p
    checks.append("pfaffian_chiral_pair:cayley_pf2_det=3/3,pauli_antisym=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PFAFFIAN_CHIRAL_PAIR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
