"""Zero-float exact verification for arXiv:2612.10414:
Character supports of Fekete vectors and criteria for cyclotomic divisibility
in Fekete polynomials (Huy, Nguyen, Tan, Tu).
"""

import hashlib
import math


def poly_mod(num: list[int], den: list[int]) -> list[int]:
    """Exact integer remainder of num(x) divided by monic den(x) in Z[x]."""
    a = num[:]
    assert den[-1] == 1
    deg_d = len(den) - 1
    for i in range(len(a) - 1, deg_d - 1, -1):
        coeff = a[i]
        if coeff != 0:
            for j in range(deg_d + 1):
                a[i - deg_d + j] -= coeff * den[j]
    rem = a[:deg_d]
    while rem and rem[-1] == 0:
        rem.pop()
    return rem


def mobius(d: int) -> int:
    tmp = d
    cnt = 0
    p = 2
    while p * p <= tmp:
        if tmp % p == 0:
            tmp //= p
            cnt += 1
            if tmp % p == 0:
                return 0
        p += 1
    if tmp > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def cyclotomic_poly(m: int) -> list[int]:
    """Compute exact Phi_m(x) iteratively over Q[x] (which has integer coefficients)."""
    # Build x^m - 1 = prod_{d | m} Phi_d(x)
    polys: dict[int, list[int]] = {1: [-1, 1]}
    for k in range(2, m + 1):
        if m % k != 0:
            continue
        cur = [-1] + [0] * (k - 1) + [1]  # x^k - 1
        for d in range(1, k):
            if k % d == 0:
                # exact polynomial division by polys[d]
                q = [0] * (len(cur) - len(polys[d]) + 1)
                rem = cur[:]
                ld = len(polys[d]) - 1
                assert polys[d][-1] == 1
                for i in range(len(cur) - 1, ld - 1, -1):
                    c = rem[i]
                    q[i - ld] = c
                    if c != 0:
                        for j in range(ld + 1):
                            rem[i - ld + j] -= c * polys[d][j]
                assert all(v == 0 for v in rem)
                cur = q
        polys[k] = cur
    return polys[m]


def main() -> None:
    checks = 0
    lines: list[str] = []

    # 1. Example 6.1 certificate: n = 3 * 37 * 67 * 151 = 1122987
    n = 3 * 37 * 67 * 151
    assert n == 1122987
    assert 67 % 63 == 4 and 151 % 63 == 25 and 37 % 63 == 37
    phi_n = 2 * 36 * 66 * 150
    assert phi_n == 712800
    assert phi_n % 7 != 0 and phi_n % 42 != 0
    checks += 4

    # Exact divisor-sum formula (eq:count-certificate) for C_{n,63}(u), u = 0..62
    factors = [3, 37, 67, 151]
    divs = [1]
    for f in factors:
        divs = divs + [d * f for d in divs]
    assert len(divs) == 16

    counts = [0] * 63
    for u in range(63):
        total = 0
        for d in divs:
            h = math.gcd(d, 63)
            if u % h != 0:
                continue
            mod = 63 // h
            limit = (n - 1) // d
            r0 = (pow(d // h, -1, mod) * (u // h)) % mod
            if r0 == 0:
                # 1 <= k <= limit with k = mod*t -> floor(limit / mod)
                cnt = limit // mod
            else:
                cnt = (limit - r0) // mod + 1 if limit >= r0 else 0
            total += mobius(d) * cnt
        counts[u] = total
    assert sum(counts) == phi_n

    B_exps = {1, 2, 5, 7, 10, 11}
    admissible_18 = {b + shift for b in B_exps for shift in (0, 21, 42)}
    assert len(admissible_18) == 18
    for u in range(63):
        if u % 3 == 0:
            assert counts[u] == 0
        elif u in admissible_18:
            assert counts[u] == 16972
        else:
            assert counts[u] == 16971
        checks += 1
    lines.append(f"ex_cert_sum={sum(counts)} max_c={max(counts)}")

    # 2. Verify Phi_63 | certificate mod (x^63 - 1), and Phi_21 nmid certificate!
    # Also verify Phi_63 | (x^63 - 1) and Phi_21 | (x^63 - 1), so divisibility of certificate poly equals divisibility of F_n(x)!
    phi63 = cyclotomic_poly(63)
    phi21 = cyclotomic_poly(21)
    assert len(phi63) - 1 == 36  # phi(63) = 36
    assert len(phi21) - 1 == 12  # phi(21) = 12
    assert poly_mod(counts, phi63) == []
    rem21 = poly_mod(counts, phi21)
    assert rem21 != []
    # Check 3 * B(x) mod phi21 equals rem21 (since S_{63,3} vanishes mod phi21 too)
    B_poly = [1 if i in B_exps else 0 for i in range(12)]
    B3 = [3 * c for c in B_poly]
    assert rem21 == B3  # deg(B) = 11 < 12 = phi(21)!
    checks += 5
    lines.append("phi63_div_yes_phi21_div_no=True")

    # 3. Four order-3 subgroups in U_63 (eq:four-lines)
    L0 = {1, 22, 43}
    L1 = {1, 4, 16}
    L2 = {1, 25, 58}
    L3 = {1, 37, 46}
    for sub in (L0, L1, L2, L3):
        assert len(sub) == 3
        for u in sub:
            assert pow(u, 3, 63) == 1
            for v in sub:
                assert (u * v) % 63 in sub
        checks += 1
    L_full = {u for u in range(1, 63) if math.gcd(u, 63) == 1 and pow(u, 3, 63) == 1}
    assert len(L_full) == 9
    assert (L0 | L1 | L2 | L3) == L_full
    for i, si in enumerate((L0, L1, L2, L3)):
        for j, sj in enumerate((L0, L1, L2, L3)):
            if i < j:
                assert (si & sj) == {1}
    checks += 3

    # 4. Theorem 1.1 & Remark 6.1 small explicit cases: F_6(x) = x + x^5 = x * Phi_8(x)
    F6 = [0, 1, 0, 0, 0, 1]
    phi8 = cyclotomic_poly(8)
    assert phi8 == [1, 0, 0, 0, 1]
    assert poly_mod(F6, phi8) == []
    # Check n = p*q example p=7, q=5: Phi_m | F_35 -> m=2, m=3, m=6 (dividing gcd(p+q=12, pq+1=36)=12!)
    F35 = [1 if 1 <= a < 35 and math.gcd(a, 35) == 1 else 0 for a in range(35)]
    for m in [2, 3, 4, 6, 12]:
        assert poly_mod(F35, cyclotomic_poly(m)) == []
        checks += 1
    checks += 2
    lines.append("f6_and_f35_exact=True")

    cert = "\n".join(lines).encode("utf-8")
    cert_sha = hashlib.sha256(cert).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
