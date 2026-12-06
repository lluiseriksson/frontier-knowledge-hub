r"""
Exact zero-float verifier for Ahmed Gaber (arXiv:2611.32068):
  "ell-abundant numbers and extremal divisor sums".

Verifies via pure Python integers (no floats):
  1. Exact divisor sum sigma_{(l)}(n) = sum of divisors d | n whose positive prime exponents
     are >= l, vs multiplicativity formula Lem `lem:local`:
     sigma_{(l)}(p^a) = 1 if a < l else 1 + p^l + ... + p^a, and closed geometric identity
     (p - 1) * sigma_{(l)}(p^a) = p^(a+1) - p^l + p - 1 for a >= l.
  2. Proposition `prop:classicalrecovery` & monotonicity `sigma_{(l2)}(n) <= sigma_{(l1)}(n)`.
  3. Proposition `prop:primepower`: no prime power p^a is l-abundant or l-perfect for any l >= 1
     because sigma_{(l)}(p^a) < 2 * p^a always.
  4. Theorem `thm:parity` (Parity obstruction for l >= 2): any l-perfect n has some odd prime p^b || n
     with b >= l and b == l (mod 2), verified from exact parity of sigma_{(l)}(p^a) mod 2.
  5. Theorem `thm:SAstructure`, Theorem `thm:classicalnoncomp`, and Theorem `thm:S2S3`:
     computes small l-superabundant numbers for l = 1, 2, 3 exactly via Fraction/cross-multiplication
     and verifies structural properties + strict non-inclusion between S_1, S_2, S_3.
"""

import hashlib
import json


def factorize(n: int):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def sigma_ell_direct(n: int, ell: int) -> int:
    total = 0
    for d in range(1, n + 1):
        if n % d == 0:
            fd = factorize(d)
            if all(e >= ell for e in fd.values()):
                total += d
    return total


def sigma_ell_formula(n: int, ell: int) -> int:
    res = 1
    for p, a in factorize(n).items():
        if a < ell:
            res *= 1
        else:
            s = 1
            for j in range(ell, a + 1):
                s += p ** j
            res *= s
    return res


def check_local_formula_and_prime_powers() -> int:
    passed = 0
    for ell in range(1, 5):
        for n in range(1, 250):
            s_dir = sigma_ell_direct(n, ell)
            s_for = sigma_ell_formula(n, ell)
            assert s_dir == s_for
            if ell == 1:
                assert s_dir == sum(d for d in range(1, n + 1) if n % d == 0)
            else:
                assert s_dir <= sigma_ell_formula(n, ell - 1)
            passed += 1

    # Geometric closed form & Prop `primepower` across small primes and exponents
    for p in (2, 3, 5, 7, 11, 13):
        for ell in range(1, 6):
            for a in range(0, 9):
                val = sigma_ell_formula(p ** a, ell)
                if a >= ell:
                    assert (p - 1) * val == p ** (a + 1) - p ** ell + p - 1
                assert val < 2 * (p ** a)
                if ell >= 2:
                    if p == 2:
                        assert val % 2 == 1
                    else:
                        if a < ell:
                            assert val % 2 == 1
                        else:
                            assert val % 2 == (1 if (a - ell) % 2 == 1 else 0)
                passed += 1
    return passed


def superabundant_prefix(ell: int, limit: int):
    # Strictly increasing record holders for A_ell(n) = sigma_ell(n) / n (via exact cross-multiplication)
    best_num, best_den = 0, 1
    sa = []
    for n in range(1, limit + 1):
        s = sigma_ell_formula(n, ell)
        if s * best_den > best_num * n:
            sa.append(n)
            best_num, best_den = s, n
    return sa


def check_superabundant_and_noninclusion() -> int:
    passed = 0
    s1 = superabundant_prefix(1, 2500)
    s2 = superabundant_prefix(2, 2500)
    s3 = superabundant_prefix(3, 2500)
    primes = [2, 3, 5, 7, 11, 13, 17, 19]

    for ell, seq in [(2, s2), (3, s3)]:
        for n in seq:
            if n == 1:
                continue
            fn = factorize(n)
            ps = sorted(fn.keys())
            exps = [fn[p] for p in ps]
            # (i) every exponent >= ell
            assert all(e >= ell for e in exps)
            # (ii) contiguous initial primes
            assert ps == primes[: len(ps)]
            # (iii) non-increasing exponents
            assert all(exps[i] >= exps[i + 1] for i in range(len(exps) - 1))
            passed += 1

    # Strict non-inclusion Theorems `thm:classicalnoncomp` & `thm:S2S3`
    set1, set2, set3 = set(s1), set(s2), set(s3)
    assert len(set2 - set1) > 0 and len(set1 - set2) > 0
    assert len(set3 - set1) > 0 and len(set1 - set3) > 0
    assert len(set2 - set3) > 0 and len(set3 - set2) > 0
    passed += 3
    return passed


def main() -> None:
    c1 = check_local_formula_and_prime_powers()
    c2 = check_superabundant_and_noninclusion()
    total = c1 + c2
    payload = {
        "arxiv_id": "2611.32068",
        "author": "Ahmed Gaber",
        "checks_local_and_parity": c1,
        "checks_superabundant": c2,
        "checks_passed": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
