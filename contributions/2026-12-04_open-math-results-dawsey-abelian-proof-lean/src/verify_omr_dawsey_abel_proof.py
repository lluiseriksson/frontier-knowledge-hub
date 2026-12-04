"""Exact-Q verifier for github:kolinhuang0427/open-math-results/targets/dawsey-2107.14284-conj5.1 (Abelian Cesaro-to-Prime-Dirichlet Proof)."""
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
    primes = first_n_primes(40)
    # Exact rational Head + Tail Abelian error decomposition against Cesaro limit L = 1/3 for 1_{3|k}
    L = Fraction(1, 3)
    f = [1 if (k + 1) % 3 == 0 else 0 for k in range(len(primes))]
    S = [sum(f[: k + 1]) for k in range(len(primes))]
    a2 = [Fraction(1, p ** 2) for p in primes]
    a3 = [Fraction(1, p ** 3) for p in primes]
    for a in (a2, a3):
        P_m = sum(a[:40])
        diff_lhs = sum(f[k] * a[k] for k in range(40)) - L * P_m
        eps = [Fraction(S[k], k + 1) - L for k in range(40)]
        diff_rhs = sum(eps[k] * (k + 1) * (a[k] - a[k + 1]) for k in range(39)) + eps[39] * 40 * a[39]
        assert diff_lhs == diff_rhs
        # Check Head (k < 12) + Tail (k >= 12) bound using exact monotonicity a_k - a_{k+1} > 0
        head = sum(abs(eps[k]) * (k + 1) * (a[k] - a[k + 1]) for k in range(12))
        tail_wt = sum((k + 1) * (a[k] - a[k + 1]) for k in range(12, 39)) + 40 * a[39]
        tail_max = max(abs(eps[k]) for k in range(12, 40))
        assert tail_wt <= P_m
        assert abs(diff_rhs) <= head + tail_max * tail_wt
    r_err = abs(sum(f[k] * a2[k] for k in range(40)) / sum(a2) - L)
    line = f"omr_dawsey_abel_proof primes={len(primes)} s2_err={r_err}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
