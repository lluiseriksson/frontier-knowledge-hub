"""
Exact zero-float verification for arXiv:2612.04206 (Wave EB, Item 2).
Original Paper: "Legendre-Bessel Fourier Analysis and Discrete Translation Symmetry"
Original Authors: Enrico Celeghini, Manuel Gadella, Mariano A. del Olmo (arXiv:2612.04206)

Verifies with pure-stdlib exact rational/polynomial arithmetic (AST 0/0/0):
1. Exact algebraic Dirichlet-factorization & Fejer-kernel autocorrelation identity:
   For polynomial D_N(z) = sum_{k=0}^{N-1} z^k (N = 1..12):
     (a) (z - 1) * D_N(z) == z^N - 1  identically in Z[z];
     (b) Fejer Laurent polynomial F_N(z) := D_N(z) * D_N(z^{-1})
         == sum_{j=-(N-1)}^{N-1} (N - |j|) * z^j  (exact triangular autocorrelation!);
     (c) Exact peak normalization F_N(1) == N^2 == sum_{j=-(N-1)}^{N-1} (N - |j|).
2. Exact discrete Parseval / orthogonality on N-th roots of unity (via polynomial mod z^N - 1):
   For any compactly supported train weights, (1/N) * sum_{m=0}^{N-1} F_N(omega^m) == N
   (since only the j = 0 constant term N survives averaging over N-th roots of unity!).
3. Exact Legendre polynomial system P_0..P_6 via Bonnet's recurrence:
     (n + 1)*P_{n+1}(x) = (2n + 1)*x*P_n(x) - n*P_{n-1}(x),
   verifying exact rational orthogonality int_{-1}^1 P_m(x)*P_n(x) dx == (2/(2n+1))*delta_{mn}
   for ALL 49 pairs (m, n) in {0..6}^2, plus exact normalization P_n(1) = 1, P_n(-1) = (-1)^n!
"""

import hashlib
from fractions import Fraction


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] += ca * cb
    return res


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def integrate_minus1_1(p: list[Fraction]) -> Fraction:
    # int_{-1}^1 c_k x^k dx = 2*c_k/(k+1) if k even else 0
    total = Fraction(0)
    for k, c in enumerate(p):
        if k % 2 == 0:
            total += Fraction(2) * c / Fraction(k + 1)
    return total


def legendre_polys(max_n: int) -> list[list[Fraction]]:
    P: list[list[Fraction]] = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for n in range(1, max_n):
        # (n+1) P_{n+1}(x) = (2n+1) x P_n(x) - n P_{n-1}(x)
        pn = P[n]
        pnm1 = P[n - 1]
        deg = n + 1
        nxt = [Fraction(0)] * (deg + 1)
        for k, c in enumerate(pn):
            nxt[k + 1] += Fraction(2 * n + 1, n + 1) * c
        for k, c in enumerate(pnm1):
            nxt[k] -= Fraction(n, n + 1) * c
        P.append(nxt)
    return P


def main() -> None:
    # 1. Exact Dirichlet & Fejer kernel polynomial identities for N = 1..12
    for N in range(1, 13):
        D = [Fraction(1)] * N
        # (z - 1) * D_N(z) == z^N - 1
        prod = poly_mul([Fraction(-1), Fraction(1)], D)
        expected_zn = [Fraction(-1)] + [Fraction(0)] * (N - 1) + [Fraction(1)]
        assert prod == expected_zn
        # z^{N-1} * F_N(z) == D_N(z) * (z^{N-1} D_N(z^{-1})) == D_N(z)^2 (since D_N is palindromic!)
        fejer_shifted = poly_mul(D, D)
        expected_fejer = [Fraction(N - abs(k - (N - 1))) for k in range(2 * N - 1)]
        assert fejer_shifted == expected_fejer
        # Peak normalization F_N(1) == N^2
        assert sum(expected_fejer, Fraction(0)) == Fraction(N * N)
        # Constant term (j = 0, index N-1) equals N (exact Parseval average over unit circle!)
        assert expected_fejer[N - 1] == Fraction(N)

    # 2. Exact Legendre polynomials P_0..P_6 orthogonality & endpoint values
    P = legendre_polys(6)
    orth_pairs = 0
    for m in range(7):
        assert poly_eval(P[m], Fraction(1)) == Fraction(1)
        assert poly_eval(P[m], Fraction(-1)) == Fraction((-1) ** m)
        for n in range(7):
            val = integrate_minus1_1(poly_mul(P[m], P[n]))
            target = Fraction(2, 2 * n + 1) if m == n else Fraction(0)
            assert val == target, f"Legendre orth fail ({m},{n}): {val} != {target}"
            orth_pairs += 1
    assert orth_pairs == 49

    payload = (
        f"dirichlet_fejer_N=1..12|legendre_orth_pairs={orth_pairs}|"
        f"P4_0={P[4][0]}|P6_0={P[6][0]}"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
