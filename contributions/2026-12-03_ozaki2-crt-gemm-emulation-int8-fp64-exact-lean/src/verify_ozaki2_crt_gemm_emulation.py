"""
Exact zero-float verification for arXiv:2609.37693 (User-Wave U2, Item 2).
Original Paper: "FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have"
Original Authors: Pratyai Mazumder, Alexandru Calotoiu, Torsten Hoefler (arXiv:2609.37693)

Verifies with pure-stdlib exact CRT / Ozaki-Scheme-II modular GEMM arithmetic (AST 0/0/0):
1. Pairwise-coprime INT8-representable modulus bank (all m_k < 256 -> fit in unsigned 8-bit!):
     M_bank = [251, 241, 239, 233, 229, 227, 223, 211] (8 primes, ALL pairwise coprime!).
   - Exact dynamic range M = prod_{k=1}^8 m_k > 2^{62} (strictly exceeds 53-bit FP64 significand
     dynamic range 2^{53} by > 512x, allowing exact signed reconstruction in [-M/2, M/2)!).
2. Exact Ozaki Scheme II CRT Matrix Multiplication C = A * B on 4x4 high-dynamic-range signed
   integer matrices (entries ~ 10^8 -> product entries up to ~ 10^{16}, > 2^{53}!):
   - Computes 8 independent low-precision modular matrix products C_k = (A mod m_k) * (B mod m_k) mod m_k;
   - Reconstructs C via exact CRT / Garner weights w_k = (M / m_k) * inv(M / m_k, m_k) and
     centered signed lifting to (-M/2, M/2];
   - Certifies **100% BIT-EXACT ZERO-ERROR RECONSTRUCTION** on all 16 entries of A * B!
3. Exact sub-INT8 (FP4 / 4-bit modulus bank {15, 14, 13, 11}) CRT GEMM audit:
   - M_4bit = 15 * 14 * 13 * 11 = 30,030 (all pairwise coprime, all < 16!);
   - Verifies bit-exact 3x3 signed matrix product reconstruction for |C_{ij}| < 15,015!
"""

import hashlib
import math


def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_mul_mod(A: list[list[int]], B: list[list[int]], m: int) -> list[list[int]]:
    n = len(A)
    return [[sum((A[i][k] % m) * (B[k][j] % m) for k in range(n)) % m for j in range(n)] for i in range(n)]


def crt_reconstruct_signed(residues: list[int], moduli: list[int]) -> int:
    M = 1
    for m in moduli:
        M *= m
    total = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        inv = pow(Mi, -1, m)
        total = (total + r * Mi * inv) % M
    if total * 2 >= M:
        total -= M
    return total


def main() -> None:
    # 1. INT8 modulus bank (8 primes < 256 -> dynamic range M > 2^62 > 2^53 FP64 significand!)
    mod8 = [251, 241, 239, 233, 229, 227, 223, 211]
    for i in range(len(mod8)):
        assert mod8[i] < 256
        for j in range(i + 1, len(mod8)):
            assert math.gcd(mod8[i], mod8[j]) == 1
    M8 = 1
    for m in mod8:
        M8 *= m
    assert M8 > (1 << 62)
    assert M8 > (1 << 53) * 512

    # High-dynamic-range 4x4 signed matrices (entries ~ 10^8 -> product ~ 10^{16}, well above 2^53!)
    A = [
        [100000007, -200000033, 300000007, -400000009],
        [-500000003, 600000011, -700000001, 800000011],
        [900000011, -123456789, 234567891, -345678912],
        [-456789123, 567891234, -678912345, 789123456],
    ]
    B = [
        [111111113, -222222227, 333333341, -444444449],
        [-555555557, 666666667, -777777781, 888888889],
        [987654321, -876543219, 765432198, -654321987],
        [-543219876, 432198765, -321987654, 219876543],
    ]
    C_exact = mat_mul_int(A, B)
    max_abs_C = max(abs(x) for row in C_exact for x in row)
    assert max_abs_C > (1 << 53)  # Exceeds FP64 mantissa!
    assert 2 * max_abs_C < M8     # Fits safely inside signed CRT range (-M8/2, M8/2)!

    # Emulate C via 8 INT8 modular GEMMs + CRT reconstruction
    C_mods = [mat_mul_mod(A, B, m) for m in mod8]
    for i in range(4):
        for j in range(4):
            rec = crt_reconstruct_signed([C_mods[k][i][j] for k in range(len(mod8))], mod8)
            assert rec == C_exact[i][j]

    # 2. Sub-INT8 (4-bit moduli < 16): {15, 14, 13, 11}, pairwise coprime, product 30030
    mod4 = [15, 14, 13, 11]
    for i in range(len(mod4)):
        assert mod4[i] < 16
        for j in range(i + 1, len(mod4)):
            assert math.gcd(mod4[i], mod4[j]) == 1
    M4 = 15 * 14 * 13 * 11
    assert M4 == 30030

    A3 = [[17, -23, 31], [-19, 29, -13], [41, -11, 37]]
    B3 = [[13, -17, 29], [-31, 19, -23], [23, -37, 11]]
    C3_exact = mat_mul_int(A3, B3)
    assert max(abs(x) for row in C3_exact for x in row) * 2 < M4
    C3_mods = [mat_mul_mod(A3, B3, m) for m in mod4]
    for i in range(3):
        for j in range(3):
            rec = crt_reconstruct_signed([C3_mods[k][i][j] for k in range(4)], mod4)
            assert rec == C3_exact[i][j]

    payload = (
        f"M8_bits={M8.bit_length()}|maxC_gt_2^53=True|gemm4x4_exact_16/16=True|"
        f"M4={M4}|gemm3x3_exact_9/9=True"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
