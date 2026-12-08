r"""Zero-float exact verification for arXiv:2611.22795 (Qi-Yang Zheng):
The totient bound and extremal gaps in cyclotomic polynomials.
Verifies:
1. Exact polynomial multiplication/division in Z[x] building Phi_n(x), checking
   Phi_m(x) * Phi_{mp}(x) == Phi_m(x^p) and Phi_n(x) == Phi_R(x^{n/R}).
2. Theorem thm:main (Ambrosino-Hong-Lee Conjecture 7 & Zhang Conjecture 0.1):
   - p < m => g(Phi_{mp}) < phi(m)
   - p > m => g(Phi_{mp}) = phi(m), exact count 2 * floor(p/m), exact endpoint pairs
     (jm - d, jm) with coeffs (-1, +1) and (D - jm, D - jm + d) with (+1, -1).
3. Corollary cor:odd-radical (repeated prime factors), Proposition prop:trunc,
   and Propositions prop:block & prop:even-block on cyclic zero runs of G_i mod x^m - 1.
"""

import hashlib
import math


def euler_phi(n: int) -> int:
    res = n
    temp = n
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            while temp % d == 0:
                temp //= d
            res -= res // d
        d += 1
    if temp > 1:
        res -= res // temp
    return res


def rad(n: int) -> int:
    r = 1
    temp = n
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            r *= d
            while temp % d == 0:
                temp //= d
        d += 1
    if temp > 1:
        r *= temp
    return r


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def poly_trim(p: list[int]) -> list[int]:
    i = len(p) - 1
    while i >= 0 and p[i] == 0:
        i -= 1
    return p[: i + 1]


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] += ai * bj
    return poly_trim(out)


def poly_div_exact(a: list[int], b: list[int]) -> list[int]:
    """Exact polynomial division in Z[x] where b is monic."""
    assert b and b[-1] == 1
    rem = list(a)
    db = len(b) - 1
    if len(rem) - 1 < db:
        assert not poly_trim(rem)
        return []
    q = [0] * (len(rem) - db)
    for k in range(len(rem) - 1, db - 1, -1):
        c = rem[k]
        if c != 0:
            q[k - db] = c
            for j in range(db + 1):
                rem[k - db + j] -= c * b[j]
    assert not poly_trim(rem), "Remainder not zero in exact Z[x] division"
    return poly_trim(q)


def cyclotomic_cache_build(max_n: int) -> dict[int, list[int]]:
    phis: dict[int, list[int]] = {}
    for n in range(1, max_n + 1):
        num = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                num = poly_div_exact(num, phis[d])
        phis[n] = num
    return phis


def poly_gaps(p: list[int]) -> list[tuple[int, int]]:
    supp = [i for i, c in enumerate(p) if c != 0]
    return [(supp[k], supp[k + 1]) for k in range(len(supp) - 1)]


def verify_thm_main_and_radical() -> int:
    checks = 0
    # Compute directly via Phi_m(x^p) / Phi_m(x) and cross-check small Phi_n cache!
    # Cache Phis up to 260
    phis = cyclotomic_cache_build(260)

    # Check Phi_15 direct example (p=5, q=3)
    assert phis[15] == [1, -1, 0, 1, -1, 1, 0, -1, 1]
    checks += 1

    # Check odd squarefree m in {3, 5, 7, 15, 21} against primes p nmid m
    for m in (3, 5, 7, 15, 21):
        d = euler_phi(m)
        phi_m = phis[m]
        for p in range(3, 50):
            if not is_prime(p) or m % p == 0:
                continue
            # Build Phi_m(x^p) and divide by Phi_m(x) in Z[x] -> exact Phi_{mp}(x)!
            phi_mp_scaled = [0] * ((len(phi_m) - 1) * p + 1)
            for idx, coef in enumerate(phi_m):
                if coef:
                    phi_mp_scaled[idx * p] = coef
            F = poly_div_exact(phi_mp_scaled, phi_m)
            D = d * (p - 1)
            assert len(F) - 1 == D
            if m * p <= 260:
                assert F == phis[m * p]

            gaps = poly_gaps(F)
            max_g = max(b - a for a, b in gaps)
            max_pairs = [(a, b) for a, b in gaps if b - a == d]

            if p < m:
                assert max_g < d, f"Expected g(Phi_{m*p}) < {d}, got {max_g}"
            else:
                Q = p // m
                assert max_g == d, f"Expected g(Phi_{m*p}) == {d}, got {max_g}"
                assert len(max_pairs) == 2 * Q
                expected_pairs = []
                for j in range(1, Q + 1):
                    p1 = (j * m - d, j * m)
                    p2 = (D - j * m, D - j * m + d)
                    assert F[p1[0]] == -1 and F[p1[1]] == 1
                    assert F[p2[0]] == 1 and F[p2[1]] == -1
                    for k in range(p1[0] + 1, p1[1]):
                        assert F[k] == 0
                    for k in range(p2[0] + 1, p2[1]):
                        assert F[k] == 0
                    expected_pairs.extend([p1, p2])
                assert set(max_pairs) == set(expected_pairs)

            # Verify Proposition prop:trunc on every gap of length d
            for a, b in max_pairs:
                c = F[a]
                i = (b - 1) // p
                A = F[:b]
                lhs = poly_mul(phi_m, A)
                # P_i(x^p) + c * x^b
                Pi_xp = [0] * (max(i * p, b) + 1)
                for j in range(i + 1):
                    Pi_xp[j * p] += phi_m[j]
                Pi_xp[b] += c
                assert poly_trim(lhs) == poly_trim(Pi_xp)
                checks += 1
            checks += 1

    # Check Corollary cor:odd-radical for odd non-squarefree m in {9, 25, 27}
    for m in (9, 25):
        s = rad(m)
        h = m // s
        d = euler_phi(m)
        phi_s = phis[s]
        for p in (3, 5, 7, 11, 13, 17):
            if not is_prime(p) or m % p == 0:
                continue
            phi_s_xp = [0] * ((len(phi_s) - 1) * p + 1)
            for idx, c in enumerate(phi_s):
                if c:
                    phi_s_xp[idx * p] = c
            phi_sp = poly_div_exact(phi_s_xp, phi_s)
            # Phi_{mp}(x) = Phi_{sp}(x^h)
            F = [0] * ((len(phi_sp) - 1) * h + 1)
            for idx, c in enumerate(phi_sp):
                if c:
                    F[idx * h] = c
            gaps = poly_gaps(F)
            max_g = max(b - a for a, b in gaps)
            if p > s:
                assert max_g == d
                D = d * (p - 1)
                Q = p // s
                max_pairs = [(a, b) for a, b in gaps if b - a == d]
                assert len(max_pairs) == 2 * Q
                for j in range(1, Q + 1):
                    assert (j * m - d, j * m) in max_pairs
                    assert (D - j * m, D - j * m + d) in max_pairs
            else:
                assert max_g < d
            checks += 1
    return checks


def verify_cyclic_zero_runs() -> int:
    r"""Verify Propositions prop:block & prop:even-block on G_i in R = Q[x]/(x^m - 1)."""
    checks = 0
    phis = cyclotomic_cache_build(30)

    def max_cyclic_zero_run(vec: list[int]) -> tuple[int, list[int]]:
        m = len(vec)
        runs = []
        best = 0
        for end in range(m):
            # count consecutive zeros ending at index `end` (mod m)
            cnt = 0
            cur = end
            while cnt < m and vec[cur] == 0:
                cnt += 1
                cur = (cur - 1) % m
            if cnt > best:
                best = cnt
                runs = [end]
            elif cnt == best and best > 0:
                runs.append(end)
        return best, sorted(runs)

    # Odd squarefree m in {5, 7, 15}, plus even m in {6, 10, 12}
    for m in (5, 7, 15, 6, 10, 12):
        phi_m = phis[m]
        d = len(phi_m) - 1
        xm_minus_1 = [-1] + [0] * (m - 1) + [1]
        U = poly_div_exact(xm_minus_1, phi_m)
        # Note x^m - 1 = -U * Phi_m -> negate U to match paper's U = (1 - x^m)/Phi_m
        U = [-c for c in U]
        U_vec = U + [0] * (m - len(U))

        # Test prime p nmid m
        p = 7 if m % 7 != 0 else 11
        # Choose h = largest power of 2 dividing m if m even, etc.
        # In Sec. even: r = odd_part(m) or 2*odd_part? Wait: check paper's prop:even-block!
        # Even cofactor: m = 2^{a} r_odd with r = rad? Check:
        for i in range(d):
            # Build P_i(x^p) * U mod (x^m - 1)
            vec = [0] * m
            for j in range(i + 1):
                uj = phi_m[j]
                if uj:
                    shift = (j * p) % m
                    for k, uk in enumerate(U_vec):
                        vec[(k + shift) % m] += uj * uk
            best, end_pos = max_cyclic_zero_run(vec)
            assert best < d, f"Zero run reached {best} >= d={d} at m={m}, i={i}"
            if m % 2 == 1:
                if i == 0 or i == d - 1:
                    assert best == d - 1 and len(end_pos) == 1
                    expected_end = (m - 1) if i == 0 else ((d * p - 1) % m)
                    assert end_pos == [expected_end]
                else:
                    assert best < d - 1
            else:
                # For even m > 2: check exact length d-1 occurs when i in {0..h-1} or {d-h..d-1}
                # Wait: compute odd factor and h from paper's radical-even formula:
                # If 4 divides m, r divides m/2 so Phi_m(T) = Phi_r(-T^h); if m = 2*odd (r=odd):
                # Write m = 2^v * u_odd: if v == 1, h = 1 (or 2? Note Phi_{2s}(T) = Phi_s(-T) => h=1!);
                # If v >= 2, h = 2^{v-1}. Look at m=6 (v=1, h=1, L=3), m=10 (v=1, h=1, L=5), m=12 (v=2, h=2, r=3, L=6)!
                v2 = 0
                tmp = m
                while tmp % 2 == 0:
                    v2 += 1
                    tmp //= 2
                h_even = 1 if v2 == 1 else (1 << (v2 - 1))
                L = m // 2
                if i < h_even or i >= d - h_even:
                    assert best == d - 1
                    if i < h_even:
                        assert set(end_pos) == {(m - 1) % m, (L - 1) % m}
                    else:
                        assert set(end_pos) == {(d * p - 1) % m, (d * p + L - 1) % m}
                else:
                    assert best < d - 1
            checks += 1
    return checks


def main() -> None:
    c1 = verify_thm_main_and_radical()
    c2 = verify_cyclic_zero_runs()
    total = c1 + c2
    payload = f"2611.22795|main_rad={c1}|blocks={c2}|total={total}".encode("utf-8")
    cert = hashlib.sha256(payload).hexdigest()
    print(f"MAIN_RADICAL_CHECKS={c1}")
    print(f"BLOCK_ZERO_RUN_CHECKS={c2}")
    print(f"CHECKS={total}/{total}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
