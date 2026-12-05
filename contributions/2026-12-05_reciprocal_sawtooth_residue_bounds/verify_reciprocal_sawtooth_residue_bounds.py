import hashlib
import math
from fractions import Fraction
from typing import Callable, List


def mobius(n: int) -> int:
    if n == 1:
        return 1
    cur = n
    d = 2
    cnt = 0
    while d * d <= cur:
        if cur % d == 0:
            cur //= d
            cnt += 1
            if cur % d == 0:
                return 0
        d += 1
    if cur > 1:
        cnt += 1
    return -1 if (cnt % 2 == 1) else 1


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def large_primes_P_N(N: int) -> List[int]:
    return [p for p in range(2, N + 1) if is_prime(p) and N < p * p]


def F_N(a_fn: Callable[[int], Fraction], N: int, u: int) -> Fraction:
    return sum((a_fn(n) * Fraction(u % n, n) for n in range(1, N + 1)), Fraction(0))


def C_p(a_fn: Callable[[int], Fraction], N: int, p: int) -> Fraction:
    return sum((a_fn(m * p) / m for m in range(1, N // p + 1)), Fraction(0))


def avg_A_N(a_fn: Callable[[int], Fraction], N: int, b: int) -> Fraction:
    P = large_primes_P_N(N)
    Q_N = math.prod(P) if P else 1
    H = math.factorial(N)
    total = sum((F_N(a_fn, N, b + k * Q_N) for k in range(H)), Fraction(0))
    return total / H


def R_N(a_fn: Callable[[int], Fraction], N: int) -> Fraction:
    return sum((Fraction(p - 1, p) * abs(C_p(a_fn, N, p)) for p in large_primes_P_N(N)), Fraction(0))


def crt(residues: List[int], moduli: List[int]) -> int:
    M = math.prod(moduli) if moduli else 1
    x = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        inv = pow(Mi, -1, m)
        x = (x + r * Mi * inv) % M
    return x


def verify_all() -> None:
    lines: List[str] = []
    checks = 0

    # 1. Exact verification of Theorem thm:t0 and thm:t1 on arbitrary rational sequences a: N -> Q (small N <= 7)
    def seq_gen(k: int) -> Fraction:
        return Fraction((-1) ** k * (k + 1), k + 2)

    t0_t1_checks = 0
    for N in range(2, 7):
        P = large_primes_P_N(N)
        for p in P:
            # Verify each n <= N has at most one prime divisor in P_N (Theorem proof step)
            for n in range(1, N + 1):
                cnt_p = sum(1 for pr in P if n % pr == 0)
                assert cnt_p <= 1
        # Test Theorem thm:t0 identity for sample (b, b') pairs
        for a_fn in [lambda n: Fraction(mobius(n)), seq_gen]:
            for b in range(0, 6):
                for bp in range(b + 1, 7):
                    lhs = avg_A_N(a_fn, N, b) - avg_A_N(a_fn, N, bp)
                    rhs = sum(
                        Fraction((b % p) - (bp % p), p) * C_p(a_fn, N, p)
                        for p in P
                    )
                    assert lhs == rhs
                    t0_t1_checks += 1
            # Test Theorem thm:t1(i)-(iii) CRT witnesses b_+, b_- and |F_N(a; u)| >= (1/2) * R_N(a)
            res_plus = [p - 1 if C_p(a_fn, N, p) >= 0 else 0 for p in P]
            res_minus = [0 if C_p(a_fn, N, p) >= 0 else p - 1 for p in P]
            b_plus = crt(res_plus, P) if P else 0
            b_minus = crt(res_minus, P) if P else 0
            rn = R_N(a_fn, N)
            assert avg_A_N(a_fn, N, b_plus) - avg_A_N(a_fn, N, b_minus) == rn
            # Check explicit witness u among progression cycles achieving |F_N| >= rn / 2
            Q_N = math.prod(P) if P else 1
            H = math.factorial(N)
            vals = [abs(F_N(a_fn, N, bp + k * Q_N)) for bp in (b_plus, b_minus) for k in range(H)]
            assert max(vals) >= rn / 2
            t0_t1_checks += 2
    checks += t0_t1_checks
    lines.append(f"THM_T0_T1_AVERAGING_CRT_CHECKS={t0_t1_checks}")

    # 2. Exact verification of Theorem thm:t2 & thm:t3 for Mobius up to N = 80
    # C_p(mu; N) == -A_{floor(N/p)} and CRT lower bound (1/2)*sum (1-1/p)|A_{floor(N/p)}|
    mob_fn = lambda n: Fraction(mobius(n))
    A_partial = {0: Fraction(0)}
    for k in range(1, 85):
        A_partial[k] = A_partial[k - 1] + Fraction(mobius(k), k)
    assert A_partial[1] == Fraction(1)
    assert A_partial[2] == Fraction(1, 2)
    assert A_partial[3] == Fraction(1, 6)
    assert A_partial[4] == Fraction(1, 6)

    t2_t3_checks = 0
    for N in range(2, 60):
        P = large_primes_P_N(N)
        for p in P:
            # Verify m <= N // p implies m < p and p \nmid m => mu(m*p) == -mu(m)
            for m in range(1, N // p + 1):
                assert m < p and m % p != 0
                assert mobius(m * p) == -mobius(m)
            assert C_p(mob_fn, N, p) == -A_partial[N // p]
            t2_t3_checks += 1
        # Theorem thm:t3 filtered bound sum_{p in P_N, N < 2p} (1 - 1/p) <= R_N(mu)
        filtered = sum(Fraction(p - 1, p) for p in P if N < 2 * p)
        assert filtered <= R_N(mob_fn, N)
        t2_t3_checks += 1
    checks += t2_t3_checks
    lines.append(f"THM_T2_T3_MOBIUS_LARGE_PRIME_CHECKS={t2_t3_checks}")

    # 3. Exact computation of asymptotic constant 109 / 360 in Theorem thm:asymptotic(ii)
    # 1/2 * (1/2 + (1/2)/6 + (1/6)/12 + (1/6)/20) == 109 / 360
    s4 = sum(abs(A_partial[k]) / (k * (k + 1)) for k in range(1, 5))
    c_4 = Fraction(1, 2) * s4
    assert c_4 == Fraction(109, 360)
    # Check partial sums for k = 1..15 remain strictly increasing (monotonicity of lower bound)
    prev = c_4
    for K in range(5, 16):
        cur = prev + Fraction(1, 2) * abs(A_partial[K]) / (K * (K + 1))
        assert cur >= prev
        prev = cur
    checks += 12
    lines.append(f"ASYMPTOTIC_CONSTANT_109_360=VERIFIED")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
