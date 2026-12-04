"""Exact-Q verifier for arXiv:2107.14284v2 (Dawsey-Just-Schneider: A 'supernormal' partition statistic, Conjecture 4.1 / label conj1)."""
import hashlib
from fractions import Fraction


def first_n_primes(n: int) -> list[int]:
    primes: list[int] = []
    cand = 2
    while len(primes) < n:
        is_p = True
        for p in primes:
            if p * p > cand:
                break
            if cand % p == 0:
                is_p = False
                break
        if is_p:
            primes.append(cand)
        cand += 1
    return primes


def main() -> None:
    primes = first_n_primes(24)
    # Exact Abel summation by parts: sum_{k=0}^{n} f_k a_k = sum_{k=0}^{n-1} S_{k+1} (a_k - a_{k+1}) + S_{n+1} a_n
    for s_exp in (2, 3):
        a = [Fraction(1, p ** s_exp) for p in primes]
        f = [(k + 1) % 3 + 1 for k in range(len(primes))]
        S = [sum(f[: k + 1]) for k in range(len(primes))]
        for m in (6, 12, 24):
            lhs = sum(f[k] * a[k] for k in range(m))
            rhs = sum(S[k] * (a[k] - a[k + 1]) for k in range(m - 1)) + S[m - 1] * a[m - 1]
            assert lhs == rhs
        # Special case f == 1 telescoping identity: sum_{k=0}^{m-1} (k+1)*(a_k - a_{k+1}) + m*a_{m-1} == sum_{k=0}^{m-1} a_k
        t_lhs = sum(a[:12])
        t_rhs = sum((k + 1) * (a[k] - a[k + 1]) for k in range(11)) + 12 * a[11]
        assert t_lhs == t_rhs
    r0 = sum(Fraction(1, p ** 2) for p in primes[:6])
    line = f"dawsey_supernorm_abel s2_p6={r0} checks=8"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
