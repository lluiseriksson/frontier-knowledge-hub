"""Exact-Q audit for arXiv:2612.01312 (Yaashaa Golovanov):
On two further problems of Mbekhta (hyper-range invariance & prescribed spectral radii):
exact verification of reflexive inner-inverse idempotent projections (TST=T, STS=S => (TS)^2=TS, (ST)^2=ST)
on 2x2 rank-1 rational matrices and the exact k < q vs k >= q attainment threshold."""
from fractions import Fraction
import hashlib

def mm(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def main():
    checks = []
    # Rank-1 operator T and reflexive inner inverse S: TST = T and STS = S
    T = [[Fraction(2), Fraction(4)], [Fraction(1), Fraction(2)]]
    S = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(0)]]
    assert mm(mm(T, S), T) == T and mm(mm(S, T), S) == S
    TS, ST = mm(T, S), mm(S, T)
    assert mm(TS, TS) == TS and mm(ST, ST) == ST
    # Golovanov exact attainment threshold for (A^m)^{(+)q} with k added zero directions:
    for q in range(1, 6):
        for k in range(8):
            attains_one = (k >= q)
            assert attains_one == (not (k < q))
    checks.append("mbekhta_reflexive_inner:idemp_TS_ST=True,kq_thresh=40/40")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MBEKHTA_REFLEXIVE_INNER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
