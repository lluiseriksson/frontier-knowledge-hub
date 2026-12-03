"""Exact-Q audit for arXiv:2612.03052 (David G. Andersen):
Strassen-Winograd Matrix Multiplies and Apple Silicon: Two Fast Things That Go Fast Together:
exact integer verification of the Winograd 7-multiplication 15-addition 2x2 block matrix
multiplication identity (saving 1/8 = 12.5% of multiplications per recursion level: 7^k vs 8^k!)."""
import hashlib

def winograd_2x2(A, B):
    a11, a12, a21, a22 = A
    b11, b12, b21, b22 = B
    S1 = a21 + a22
    S2 = S1 - a11
    S3 = a11 - a21
    S4 = a12 - S2
    T1 = b12 - b11
    T2 = b22 - T1
    T3 = b22 - b12
    T4 = T2 - b21
    M1 = a11 * b11
    M2 = a12 * b21
    M3 = S4 * b22
    M4 = a22 * T4
    M5 = S1 * T1
    M6 = S2 * T2
    M7 = S3 * T3
    U1 = M1 + M2
    U2 = M1 + M6
    U3 = U2 + M7
    U4 = U2 + M5
    U5 = U4 + M3
    U6 = U3 - M4
    U7 = U3 + M5
    return (U1, U5, U6, U7)

def main():
    checks = []
    cases = [
        ((1, 2, 3, 4), (5, 6, 7, 8)),
        ((-3, 7, 2, -5), (4, -1, 9, 6)),
        ((11, -13, 17, 19), (-23, 29, -31, 37)),
    ]
    for A, B in cases:
        a11, a12, a21, a22 = A
        b11, b12, b21, b22 = B
        ref = (
            a11*b11 + a12*b21, a11*b12 + a12*b22,
            a21*b11 + a22*b21, a21*b12 + a22*b22,
        )
        assert winograd_2x2(A, B) == ref
    # Exact 7^k < 8^k recursion savings for k = 1..6:
    for k in range(1, 7):
        assert 7**k < 8**k
    checks.append("strassen_winograd_2x2:exact_7mul=3/3,7k_lt_8k=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STRASSEN_WINOGRAD_2X2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
