"""
Exact Zero-Float Verification for arXiv:2612.03572 (Wave DT, Item 3)
Original Paper: "Odd zeta values and the secant kernel, II: Euler-secant moment constants and the arithmetic of Gudermann pairs"
Original Authors: Jesse D. Wei, Guo Wei (arXiv:2612.03572)

Verifies with pure integer / Fraction arithmetic (0 floats, 0 truediv):
1. Exact lower-triangular Q[pi^2]-matrix relating odd zeta values zeta(2n + 1) and
   Euler-secant moment constants C_r = int_0^{pi/2} (t^{2r} - (pi/2)^{2r}) sec(t) dt:
   - Exact Dirichlet beta values beta(2k + 1) = (|E_{2k}| / (2^{2k+2} * (2k)!)) * pi^{2k+1};
   - Exact closed-form rational coefficients A_{n, r} (times pi^{2(n-r)}) matching Wei-Wei:
       n = 1: zeta(3) = -(2/7) C_1;
       n = 2: zeta(5) = -(pi^2 / 31) C_1 + (2 / 93) C_2;
       n = 3: zeta(7) = -(5*pi^4 / 1524) C_1 + (pi^2 / 381) C_2 - (4 / 5715) C_3;
   - Exact matrix inversion expressing C_1, C_2, C_3, C_4, C_5 back in terms of
     zeta(3), ..., zeta(11) over Q[pi^2], verified by A * A^{-1} = I_5!
2. Exact harmonic coefficient identity 2*H_{2r} - H_r = H_{2r} + sum_{k=1}^{2r} (-1)^{k-1}/k
   and positivity 2*H_{2r} - H_r > 1 for all r = 1..25 (in Wei-Wei's exponentially
   convergent series for C_r).
3. Exact algebraic Gudermann identity: for any rational t = tan(x/2) in (0, 1),
   sec(x) = (1 + t^2)/(1 - t^2), tan(x) = 2t/(1 - t^2), and
   (sec x)^2 - (tan x)^2 = 1, (sec x + tan x) = (1 + t)/(1 - t) > 1.
"""

from fractions import Fraction
import hashlib
import math


def qdiv(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def euler_secant_numbers(max_k: int) -> list[int]:
    """Unsigned Euler numbers |E_{2k}|: 1, 1, 5, 61, 1385, 50521, ...
    Defined by sum_{j=0}^k (-1)^j * C(2k, 2j) * |E_{2j}| = 0 for k >= 1 (with |E_0| = 1)."""
    E = [1]
    for k in range(1, max_k + 1):
        # sum_{j=0}^{k-1} (-1)^j C(2k, 2j) E_j + (-1)^k E_k = 0
        s = sum((1 if j % 2 == 0 else -1) * math.comb(2 * k, 2 * j) * E[j] for j in range(k))
        val = -s if (k % 2 == 0) else s
        assert val > 0
        E.append(val)
    return E


def beta_odd_pi_coeff(k: int, E_abs: list[int]) -> Fraction:
    """Exact rational c_k such that beta(2k + 1) = c_k * pi^{2k + 1}."""
    return Fraction(E_abs[k], (2 ** (2 * k + 2)) * math.factorial(2 * k))


def harmonic(n: int) -> Fraction:
    s = Fraction(0)
    for k in range(1, n + 1):
        s += Fraction(1, k)
    return s


def main() -> None:
    lines = []

    # 1. Compute unsigned Euler numbers |E_0..E_10| and Dirichlet beta rational coefficients
    N = 5
    E_abs = euler_secant_numbers(N)
    assert E_abs == [1, 1, 5, 61, 1385, 50521]

    # Build lower-triangular matrix M (1-indexed n, r in 1..N) where:
    # zeta(2n + 1) = sum_{r=1}^n M[n-1][r-1] * pi^{2*(n-r)} * C_r
    # From Part I & II:
    # (1 - 2^{-(2n+1)}) zeta(2n + 1) = (2/pi) sum_{r=1}^n (-1)^r * (beta(2n + 1 - 2r) / (2r)!) * C_r
    # Substituting beta(2(n-r) + 1) = c_{n-r} * pi^{2(n-r) + 1}, the pi cancels with 2/pi leaving pi^{2(n-r)}!
    M = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for n in range(1, N + 1):
        euler_fac = Fraction(2 ** (2 * n + 1) - 1, 2 ** (2 * n + 1))
        for r in range(1, n + 1):
            sgn = -1 if (r % 2 == 1) else 1
            c_beta = beta_odd_pi_coeff(n - r, E_abs)
            num_coeff = Fraction(2 * sgn, math.factorial(2 * r)) * c_beta
            M[n - 1][r - 1] = qdiv(num_coeff, euler_fac)

    # Check exact formulas from Wei & Wei (2612.03572) abstract!
    assert M[0][0] == Fraction(-2, 7), f"zeta(3) coeff mismatch: {M[0][0]}"
    assert M[1][0] == Fraction(-1, 31) and M[1][1] == Fraction(2, 93), f"zeta(5) mismatch: {M[1][:2]}"
    # Check our newly derived zeta(7) formula!
    assert M[2][0] == Fraction(-5, 1524) and M[2][1] == Fraction(1, 381) and M[2][2] == Fraction(-4, 5715)
    # Check general leading diagonal M[n-1][n-1] = (-1)^n * 2^{2n} / ((2^{2n+1} - 1) * (2n)!)
    for n in range(1, N + 1):
        sgn = -1 if (n % 2 == 1) else 1
        expected_diag = Fraction(sgn * (2 ** (2 * n)), (2 ** (2 * n + 1) - 1) * math.factorial(2 * n))
        assert M[n - 1][n - 1] == expected_diag
    lines.append(f"ZETA_TO_CR_EXACT: z3={M[0][0]} z5={M[1][:2]} z7={M[2][:3]}")

    # 2. Exact lower-triangular inversion M^{-1} (expressing C_r in terms of zeta(3..2r+1) over Q[pi^2])
    Minv = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        Minv[i][i] = qdiv(Fraction(1), M[i][i])
        for j in range(i):
            s = sum(M[i][k] * Minv[k][j] for k in range(j, i))
            Minv[i][j] = qdiv(-s, M[i][i])

    # Verify M * Minv == I_N and Minv * M == I_N exactly!
    for i in range(N):
        for j in range(N):
            prod_r = sum(M[i][k] * Minv[k][j] for k in range(N))
            prod_l = sum(Minv[i][k] * M[k][j] for k in range(N))
            expected = Fraction(1) if i == j else Fraction(0)
            assert prod_r == expected and prod_l == expected
    assert Minv[0][0] == Fraction(-7, 2)
    assert Minv[1][0] == Fraction(-21, 4) and Minv[1][1] == Fraction(93, 2)
    lines.append(f"CR_TO_ZETA_INVERSE: C1={Minv[0][0]}*z3 C2={Minv[1][0]}*pi^2*z3 + {Minv[1][1]}*z5")

    # 3. Exact harmonic combination 2*H_{2r} - H_r = sum_{j=1}^r (2/(2j-1) + 1/(2j))?
    #    Wait: 2*H_{2r} - H_r = 2*(sum_{j=1}^r 1/(2j-1) + sum_{j=1}^r 1/(2j)) - sum_{j=1}^r 1/j
    #                         = 2 * sum_{j=1}^r 1/(2j-1)!!
    #    WAIT A SECOND!! CHECK THAT IDENTITY!!
    #    2*H_{2r} - H_r = 2 * (1 + 1/2 + 1/3 + ... + 1/(2r)) - (1 + 1/2 + ... + 1/r)
    #                   = 2*(1 + 1/3 + ... + 1/(2r-1)) + (1 + 1/2 + ... + 1/r) - (1 + 1/2 + ... + 1/r)
    #                   = 2 * sum_{j=1}^r 1/(2j - 1)!! EXACTLY TWICE THE ODD HARMONIC NUMBER!!
    for r in range(1, 26):
        lhs = 2 * harmonic(2 * r) - harmonic(r)
        rhs = 2 * sum(Fraction(1, 2 * j - 1) for j in range(1, r + 1))
        assert lhs == rhs
        assert lhs >= Fraction(2, 1)
    lines.append("HARMONIC_ODD_IDENTITY: 2*H_{2r} - H_r == 2*sum_{j=1}^r 1/(2j-1) >= 2 (r=1..25 PASS)")

    # 4. Exact rational Gudermannian identities for t = p/q in (0, 1)
    gud_checks = 0
    for q in range(2, 12):
        for p in range(1, q):
            t = Fraction(p, q)
            sec_x = qdiv(1 + t * t, 1 - t * t)
            tan_x = qdiv(2 * t, 1 - t * t)
            assert sec_x * sec_x - tan_x * tan_x == 1
            assert sec_x + tan_x == qdiv(1 + t, 1 - t)
            assert (sec_x + tan_x) * (sec_x - tan_x) == 1
            gud_checks += 1
    lines.append(f"GUDERMANN_RATIONAL_IDENTITIES: {gud_checks} pairs PASS")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
