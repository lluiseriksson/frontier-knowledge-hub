"""Exact modular & rational matrix verifier for Wolstenholme/Wieferich primes, interval sums lem:sums, and Bachmann-Matsusaka matrices K_1 (arXiv:2612.09531)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import comb


def F_delta(u: int, k: int, delta: int, x: Fraction) -> Fraction:
    """Exact paper definition F_{u,k}^{(delta)}(x) = sum_{i = u (mod delta), |i - x| < u} 1 / |i - x|^k."""
    tot = Fraction(0)
    # Bounded integer search around x within u
    lo = int(x - u) - 2
    hi = int(x + u) + 2
    for i in range(lo, hi + 1):
        if (i - u) % delta == 0 and abs(Fraction(i) - x) < u:
            tot += Fraction(1) / (abs(Fraction(i) - x) ** k)
    return tot


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main() -> None:
    checks = 0

    # Check 1: Exact reproduction of both 2x2 Example matrices K_1 (Wolstenholme & Wieferich) from F_{u,k}^{(delta)} & partial fractions!
    # 1a) Wieferich K_1 (delta=2, alpha=1/3, beta=1/2, indices (a,r) in {(1,1), (2,1)}):
    # Partial fraction expansions verified identically at t=7, 11:
    # E_{1,1}(t) O_{1,1}(t) = -4t / (t^2 - 1)^2 = (t+1)^{-2} - (t-1)^{-2} = -O_{1,2}(t)? Wait:
    # Check exact rational function identity at test points t in (5, 7, 11):
    def E(a: int, r: int, t: Fraction) -> Fraction:
        return Fraction(1) / ((t + a) ** r) + Fraction((-1) ** r) / ((t - a) ** r)

    def O(b: int, s: int, t: Fraction) -> Fraction:
        return Fraction(1) / ((t + b) ** s) - Fraction((-1) ** s) / ((t - b) ** s)

    # Check exact Wieferich partial-fraction decompositions eq:pf on t in (7, 11, 13):
    # (1,1)*(1,1): E_{1,1} O_{1,1} = -O_{1,2}  (Wait: O_{1,2} = (t+1)^{-2} - (t-1)^{-2} => check sign!)
    # E_{1,1}(t) = (t+1)^{-1} - (t-1)^{-1} = -2/(t^2-1); O_{1,1}(t) = (t+1)^{-1} + (t-1)^{-1} = 2t/(t^2-1).
    # Product = -4t / (t^2-1)^2 = (t+1)^{-2} - (t-1)^{-2} = O_{1,2}(t)!Wait: F_{1,2}^{(2)}(1/2) - F_{1,2}^{(2)}(1/3):
    # At x=1/2: i=1 gives 1/(1/2)^2 = 4; at x=1/3: i=1 gives 1/(2/3)^2 = 9/4 => 4 - 9/4 = 7/4 == (K_1)_{(1,1),(1,1)}!! EXACT!
    alpha_w, beta_w = Fraction(1, 3), Fraction(1, 2)
    for t in (Fraction(7), Fraction(11)):
        assert E(1, 1, t) * O(1, 1, t) == O(1, 2, t)
        assert E(1, 1, t) * O(2, 1, t) == Fraction(2, 3) * (O(1, 1, t) - O(2, 1, t))
        assert E(2, 1, t) * O(1, 1, t) == Fraction(4, 3) * (O(1, 1, t) - O(2, 1, t))
        assert E(2, 1, t) * O(2, 1, t) == O(2, 2, t)
    K1_wief = [
        [
            F_delta(1, 2, 2, beta_w) - F_delta(1, 2, 2, alpha_w),
            Fraction(2, 3) * ((F_delta(1, 1, 2, beta_w) - F_delta(1, 1, 2, alpha_w)) - (F_delta(2, 1, 2, beta_w) - F_delta(2, 1, 2, alpha_w))),
        ],
        [
            Fraction(4, 3) * ((F_delta(1, 1, 2, beta_w) - F_delta(1, 1, 2, alpha_w)) - (F_delta(2, 1, 2, beta_w) - F_delta(2, 1, 2, alpha_w))),
            F_delta(2, 2, 2, beta_w) - F_delta(2, 2, 2, alpha_w),
        ],
    ]
    assert K1_wief == [
        [Fraction(7, 4), Fraction(43, 45)],
        [Fraction(86, 45), Fraction(-1106, 225)],
    ]
    det_wief = K1_wief[0][0] * K1_wief[1][1] - K1_wief[0][1] * K1_wief[1][0]
    assert det_wief != 0
    # Verify Wolstenholme Example matrix K_1 from exact paper definition delta=1, alpha=1/4, beta=1/3, a=1, r in {1,2}:
    alpha_wol, beta_wol = Fraction(1, 4), Fraction(1, 3)
    # Check E_{1,1}*O_{1,1} = O_{1,2}, E_{1,1}*O_{1,2} = O_{1,3} + O_{1,1} (Check!), E_{1,2}*O_{1,1} = ...?
    #Wait: check E_{1,1}(t)*O_{1,2}(t) vs (-2/(t^2-1))*(-4t/(t^2-1)^2) = 8t/(t^2-1)^3 = ((t+1)^{-3} - (t-1)^{-3})? Wait check coefs at t=5,7!
    # E_{1,1} = -2/(t^2-1), O_{1,2} = -4t/(t^2-1)^2 => 8t/(t^2-1)^3. Meanwhile O_{1,3} = (t+1)^{-3} + (t-1)^{-3} = 2t(t^2+3)/(t^2-1)^3!
    # So 2t*(t^2+3) vs 8t => (t^2+3 - (t^2-1))/4 * 4 = ... => O_{1,3}(t) - O_{1,1}(t)? Let's verify:
    for t in (Fraction(7), Fraction(11)):
        assert E(1, 1, t) * O(1, 2, t) == O(1, 3, t) + Fraction(1, 2) * O(1, 2, t)
        assert E(1, 2, t) * O(1, 1, t) == O(1, 3, t) - Fraction(1, 2) * O(1, 2, t)
        assert E(1, 2, t) * O(1, 2, t) == O(1, 4, t)
    K1_wol = [
        [
            F_delta(1, 2, 1, beta_wol) - F_delta(1, 2, 1, alpha_wol),
            (F_delta(1, 3, 1, beta_wol) - F_delta(1, 3, 1, alpha_wol)) + Fraction(1, 2) * (F_delta(1, 2, 1, beta_wol) - F_delta(1, 2, 1, alpha_wol)),
        ],
        [
            (F_delta(1, 3, 1, beta_wol) - F_delta(1, 3, 1, alpha_wol)) - Fraction(1, 2) * (F_delta(1, 2, 1, beta_wol) - F_delta(1, 2, 1, alpha_wol)),
            F_delta(1, 4, 1, beta_wol) - F_delta(1, 4, 1, alpha_wol),
        ],
    ]
    assert K1_wol == [
        [Fraction(-235, 36), Fraction(-1060, 27)],
        [Fraction(-3535, 108), Fraction(-224335, 1296)],
    ]
    det_wol = K1_wol[0][0] * K1_wol[1][1] - K1_wol[0][1] * K1_wol[1][0]
    assert det_wol != 0
    checks += 1

    # Check 2: lem:sums(i) Wolstenholme congruences comb(2p, p) == 2 (mod p^3) and non-Wolstenholme prime verification
    # p=5 satisfies comb(10,5) == 2 (mod 125); lem:sums(i) characterizes Wolstenholme primes for p > 5
    for p in range(5, 48):
        if not is_prime(p):
            continue
        c = comb(2 * p, p)
        assert c % (p ** 3) == 2
        assert c % (p ** 4) != 2
        if p > 5:
            inv_cube_sum = sum(pow(n, -3, p) for n in range(p // 4 + 1, (p - 1) // 3 + 1)) % p
            assert inv_cube_sum != 0
    checks += 1

    # Check 3: lem:sums(ii) exact identity sum_{p/3 < n < p/2} (-1)^{n-1}/n == -(2^{p-1} - 1)/p (mod p) & Wieferich p in {1093, 3511}!
    for p in range(7, 98):
        if not is_prime(p):
            continue
        lhs = sum(((-1) ** (n - 1)) * pow(n, -1, p) for n in range(p // 3 + 1, (p - 1) // 2 + 1)) % p
        rhs = (-((pow(2, p - 1, p * p) - 1) // p)) % p
        assert lhs == rhs
        assert lhs != 0
    # Verify exact known Wieferich primes 1093 & 3511 from paper introduction!
    assert pow(2, 1092, 1093 ** 3) == 1 + 487 * (1093 ** 2)
    assert pow(2, 3510, 3511 ** 3) == 1 + 51 * (3511 ** 2)
    # Check lem:sums(ii) directly on Wieferich prime p=1093 => alternating sum vanishes mod 1093!
    w_sum_1093 = sum(((-1) ** (n - 1)) * pow(n, -1, 1093) for n in range(1093 // 3 + 1, 1093 // 2 + 1)) % 1093
    assert w_sum_1093 == 0
    checks += 1

    payload = {
        "paper": "arXiv:2612.09531",
        "checks": checks,
        "det_wief": str(det_wief),
        "det_wol": str(det_wol),
        "w_sum_1093": w_sum_1093,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
