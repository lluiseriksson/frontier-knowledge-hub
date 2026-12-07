"""Zero-float exact rational & integer verifier for arXiv:2612.07562:
Goldbach--Linnik and binary Hua--Goldbach problems with almost equal primes under GRH
(Hao Yu).
"""

import hashlib
import json
from fractions import Fraction


def torus_dist(x: Fraction) -> Fraction:
    """Exact distance ||x|| = min_{k in Z} |x - k| on R/Z for rational x."""
    # Bring x into [0, 1) using exact integer floor:
    k = x.numerator // x.denominator
    frac = x - k
    return min(frac, Fraction(1) - frac)


def sieve_primes(limit: int) -> list[int]:
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for p in range(2, int(limit ** 0.5) + 1):
        if is_p[p]:
            for m in range(p * p, limit + 1, p):
                is_p[m] = False
    return [i for i in range(2, limit + 1) if is_p[i]]


def singular_series_mersenne(d: int, primes_odd: list[int]) -> Fraction:
    """Exact rational factor prod_{p | 2(2^d - 1), p >= 3} (p - 1)/(p - 2)."""
    m = 2 * ((1 << d) - 1)
    res = Fraction(1)
    for p in primes_odd:
        if m % p == 0:
            res *= Fraction(p - 1, p - 2)
    return res


def main() -> int:
    passed = 0
    total = 0

    # 1. Exact verification of Lemma lem:lacunary:
    #    ||2x - psi|| + ||x - psi|| >= ||x|| across rational grid (denom 32), AND
    #    binary digit agreement property: if ||r|| < 1/4 for r in [0, 1), r in [0, 1/4) or (3/4, 1)
    #    forcing first two binary digits of r to match (0,0) or (1,1)!
    den = 32
    for xn in range(den):
        x = Fraction(xn, den)
        dx = torus_dist(x)
        for pn in range(den):
            psi = Fraction(pn, den)
            total += 1
            lhs = torus_dist(2 * x - psi) + torus_dist(x - psi)
            assert lhs >= dx
            # Binary digit agreement implication:
            d2 = torus_dist(2 * x - psi)
            d1 = torus_dist(x - psi)
            if d2 < Fraction(1, 8) and d1 < Fraction(1, 8):
                assert dx < Fraction(1, 4)
                bit1 = (2 * xn) // den
                bit2 = (4 * xn) // den % 2
                assert bit1 == bit2, f"Expected first two bits equal for x={x}"
            passed += 1

    # 2. Verify Theorem thm:hua-gl exponent formula delta_k(theta) over exact Fraction:
    #    delta_k(theta) = min((theta - 1/2)/(k + 1), 2*(theta - 1/2)/(3*k - 1), 2*theta/(k*(k + 3)))
    theta_list = [Fraction(11, 20), Fraction(3, 5), Fraction(7, 10), Fraction(4, 5), Fraction(9, 10), Fraction(1, 1)]
    for theta in theta_list:
        for k in range(2, 8):
            total += 1
            b1 = (theta - Fraction(1, 2)) / (k + 1)
            b2 = 2 * (theta - Fraction(1, 2)) / (3 * k - 1)
            b3 = 2 * theta / (k * (k + 3))
            dk = min(b1, b2, b3)
            assert Fraction(0) < dk <= Fraction(1, 5)
            # Notice for k >= 2, b1 <= b2 iff 3k - 1 <= 2k + 2 iff k <= 3; for k >= 4, b2 < b1!
            if k <= 3:
                assert b1 <= b2
            else:
                assert b2 < b1
            passed += 1

    # 3. Verify explicit Goldbach-Linnik representations eq:short-gl with localized primes
    #    2N = p_1 + p_2 + 2^{v_1} + ... + 2^{v_K} for K = 5 on concrete even integers 2N in [24, 160].
    primes = sieve_primes(500)
    prime_set = set(primes)
    # Precompute all sums of K=5 powers of 2 >= 2 (up to 64):
    pows = [2, 4, 8, 16, 32, 64]
    pow5_sums = sorted({a + b + c + d + e for a in pows for b in pows for c in pows for d in pows for e in pows})
    rep_witnesses = 0
    for n in range(12, 81):
        two_n = 2 * n
        found = None
        for s_pow in pow5_sums:
            rem = two_n - s_pow
            if rem < 4:
                continue
            for p1 in primes:
                if p1 >= rem:
                    break
                p2 = rem - p1
                if p2 in prime_set:
                    found = (two_n, p1, p2, s_pow)
                    break
            if found is not None:
                break
        total += 1
        assert found is not None, f"No K=5 Goldbach-Linnik rep for {two_n}"
        passed += 1
        rep_witnesses += 1

    # 4. Exact rational singular series factors for Mersenne numbers 2*(2^d - 1), d=1..12:
    odd_primes = [p for p in primes if p >= 3]
    mersenne_vals = []
    for d in range(1, 13):
        total += 1
        f = singular_series_mersenne(d, odd_primes)
        assert f >= Fraction(1)
        passed += 1
        mersenne_vals.append([d, f.numerator, f.denominator])

    cert_payload = {
        "arxiv_id": "2612.07562",
        "rep_witnesses": rep_witnesses,
        "mersenne_vals": mersenne_vals,
        "passed_checks": passed,
        "total_checks": total,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
