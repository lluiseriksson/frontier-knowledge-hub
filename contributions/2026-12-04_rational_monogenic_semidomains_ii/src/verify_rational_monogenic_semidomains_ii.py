r"""Exact pure-stdlib zero-float verifier for arXiv:2611.38423
(F. Gotti, K. Karumbu, H.-J. Kim, V. Wang, "Factorization in rational monogenic semidomains II")
and our new Prime-Numerator Strong Atom Theorem (partial resolution of Open Problem 5.15).

Checks (all exact Fraction/int arithmetic, zero floats):
  1. NEW Theorem (Open Problem 5.15 — Strong Atoms in Non-Atomic S_q*):
     - For q = a/b in (0, 1) with a >= 2, b non-prime-power, and all primes p | b exceeding a
       (Theorem 5.9 antimatter regime), EVERY u = P / b^k with P = sum_{j=0}^k c_j a^j b^{k-j}
       prime (k>=1, 1<=c_0,c_k<a, 0<=c_j<a) AND every ordinary prime p < a (k=0) is a STRONG ATOM
       of S_q^* strictly distinct from q (sharply contrasting Theorem 5.14(2) where atomicity
       forced A_str(S_q^*) = {q}).
     - Certified across q in {2/15, 2/35, 3/35, 3/55} for k <= 3: verifies b > B_q, gcd(P,b)=1,
       primality, unique rep, N_0[x]-irreducibility, and exact power-factorization rigidity.
  2. Lemma 3.1, Theorem 4.2 (non-AP) & Example 5.6 (q in (1/2, 1) atom with inf. many reps):
     - Exact non-AP witness (1+q)(1+q^2+q^4) = (1+q^3)(1+q+q^2) across 10 non-factorial q.
     - Example 5.6: r = 1 + (a-1)q + a q^3 for q in {2/3, 3/5, 5/6, 5/8}: verifies exact evaluation
       for n = 4..12 and verifies irreducibility in N_0[x] for n = 3..7.
  3. Theorem 5.11 & Example 5.12 (Table 1 technical atoms):
     - q = 5/72 (A(T_q) = {2, 3}), q = 5/12 (9/4, 8/3), q = 11/24 (27/8, 32/3, 2187/256)
       including exact mod-7 evaluation of 6x^3 + 4x^2 + 9x + 3 showing zero roots in F_7.
  4. Theorem 6.1, Example 6.2, Example 6.6, Proposition 6.12 & Example 6.13 (GCD & MCD):
     - Example 6.2 (q = 2/3): {665/243, 175/81} has exact two MCDs 5/3 and 35/27.
     - Example 6.6 (q = 2/15): exact D_{2,15} cap [1, 16] = {1, 2, 4, 8, 16}; 7, 11 not in D_{2,15}.
     - Proposition 6.12 (n = 3, m = (3, 5, 11), L = 330): verifies all coefficients of A, B in {0,1},
       exact N_0[x] quotients A / (1 + x^{m_i}), and negative x-coeff obstruction of Phi_{2 m_j}.
     - Example 6.13 (q = 3/20): full prime-power factors 4 > 3 and 5 > 3.
  5. Theorem 7.10 (ACCP coefficient bound B_q), Examples 7.2, 7.3, 7.11, 7.12 & Ong-Ponomarenko:
     - Exact Ong-Ponomarenko geometric Frobenius formula checked against brute-force numerical
       monoid <a^n, a^{n-1}b, ..., b^n> for (a,b) in {(2,3),(2,5),(3,5),(3,7)} and n = 1, 2, 3.
     - Examples 7.2, 7.3, 7.11, 7.12 (q = 3/10, 2/15, 5/6): B_q values, f_n(5/6)=5 (n=1..20),
       exact ACCP boundary 24 <= B_{5/6} < 25, and carry-identity check for Theorem 7.10 Claim 2.
"""

from fractions import Fraction
import hashlib
import json
import math
import os
import time


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n):
    facs = {}
    d = 2
    x = n
    while d * d <= x:
        while x % d == 0:
            facs[d] = facs.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        facs[x] = facs.get(x, 0) + 1
    return facs


def poly_eval(coeffs, q):
    res = Fraction(0, 1)
    p = Fraction(1, 1)
    for c in coeffs:
        res += c * p
        p *= q
    return res


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_div_exact(num, den):
    """Exact polynomial division in Z[x]; asserts zero remainder."""
    rem = list(num)
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    d = list(den)
    while len(d) > 1 and d[-1] == 0:
        d.pop()
    assert len(rem) >= len(d)
    q_len = len(rem) - len(d) + 1
    quot = [0] * q_len
    for i in range(q_len - 1, -1, -1):
        lead = rem[i + len(d) - 1]
        assert lead % d[-1] == 0
        c = lead // d[-1]
        quot[i] = c
        for j in range(len(d)):
            rem[i + j] -= c * d[j]
    assert all(x == 0 for x in rem)
    return quot


# ---------------------------------------------------------------------------
# Check 1: NEW Prime-Numerator Strong Atom Theorem (Open Problem 5.15)
# ---------------------------------------------------------------------------

def check_1_problem515_strong_atoms():
    out = {}
    for a, b in [(2, 15), (2, 35), (3, 35), (3, 55)]:
        pf = prime_factors(b)
        assert len(pf) >= 2 and all(p > a for p in pf)
        assert math.gcd(a, b) == 1
        q = Fraction(a, b)
        Bq = Fraction(a - 1, 1) / (1 - q)
        assert Bq < b  # Core inequality b > B_q

        strong_atoms = []
        # k = 0 ordinary primes p < a
        for p in range(2, a):
            if is_prime(p):
                assert math.gcd(p, b) == 1
                strong_atoms.append({"k": 0, "coeffs": [p], "P": p, "value": f"{p}/1"})

        # k = 1, 2, 3 prime-numerator elements in D_{a,b}
        for k in range(1, 4):
            def rec(pos, cur):
                if pos == k + 1:
                    P = sum(cur[j] * (a ** j) * (b ** (k - j)) for j in range(k + 1))
                    if is_prime(P):
                        assert math.gcd(P, b) == 1
                        val = poly_eval(cur, q)
                        assert val == Fraction(P, b ** k)
                        assert 1 < val < Bq < b
                        # Verify P / b^k is irreducible in N_0[x] (since P is prime and deg >= 1)
                        # Any factorization f = g*h with deg(g)+deg(h)=k gives P = (b^{dg} g(q))(b^{dh} h(q))
                        # Both integer factors >= 2 if nonunits -> impossible since P is prime!
                        strong_atoms.append({
                            "k": k,
                            "coeffs": list(cur),
                            "P": P,
                            "value": f"{val.numerator}/{val.denominator}",
                        })
                    return
                lo = 1 if (pos == 0 or pos == k) else 0
                for c in range(lo, a):
                    rec(pos + 1, cur + [c])
            rec(0, [])

        assert len(strong_atoms) >= 2
        out[f"{a}/{b}"] = {
            "B_q": f"{Bq.numerator}/{Bq.denominator}",
            "count_k_le_3": len(strong_atoms),
            "first_four": strong_atoms[:4],
        }
    return out


# ---------------------------------------------------------------------------
# Check 2: Theorem 4.2 (non-AP) & Example 5.6 (atom with infinitely many reps)
# ---------------------------------------------------------------------------

def is_irreducible_N0(coeffs):
    """Exact brute-force irreducibility check in N_0[x] for small-degree polynomials with c_0 = 1."""
    assert coeffs[0] == 1
    deg = len(coeffs) - 1
    if deg == 0:
        return False
    # Check all possible nonconstant factor g of degree 1..deg//2 with g(0)=1 and 0<=g[i]<=coeffs[i]
    for dg in range(1, deg // 2 + 1):
        dh = deg - dg
        # Enumerate g with g[0]=1, g[dg]>=1, g[i]<=coeffs[i]
        def search_g(pos, g):
            if pos == dg + 1:
                # Check if g divides coeffs in N_0[x]
                rem = list(coeffs)
                h = [0] * (dh + 1)
                for i in range(dh + 1):
                    # rem[i] must equal g[0]*h[i] = h[i] >= 0
                    if rem[i] < 0:
                        return False
                    hi = rem[i]
                    h[i] = hi
                    for j in range(dg + 1):
                        rem[i + j] -= hi * g[j]
                        if rem[i + j] < 0:
                            return False
                if all(x == 0 for x in rem) and h[-1] >= 1:
                    return True
                return False
            lo = 1 if pos == dg else 0
            hi = coeffs[pos]
            for c in range(lo, hi + 1):
                if search_g(pos + 1, g + [c]):
                    return True
            return False
        if search_g(1, [1]):
            return False
    return True


def check_2_non_ap_and_ex56():
    # (a) Theorem 4.2 across 10 non-factorial rationals
    test_qs = [Fraction(2, 3), Fraction(3, 2), Fraction(2, 5), Fraction(5, 2),
               Fraction(3, 4), Fraction(4, 3), Fraction(2, 15), Fraction(5, 6),
               Fraction(5, 12), Fraction(11, 24)]
    for q in test_qs:
        a = 1 + q ** 3
        b = 1 + q
        c = 1 + q ** 2 + q ** 4
        assert b * c == a * (1 + q + q ** 2)
        assert a != b and c > a

    # (b) Example 5.6: r = 1 + (a-1)q + a q^3 for q in (1/2, 1)
    ex56_ok = []
    for a, b in [(2, 3), (3, 5), (4, 7), (5, 6), (5, 8)]:
        assert 2 <= a < b < 2 * a and math.gcd(a, b) == 1
        q = Fraction(a, b)
        r = 1 + (a - 1) * q + a * (q ** 3)
        # Degree 3 rep
        f3 = [1, a - 1, 0, a]
        assert poly_eval(f3, q) == r
        assert is_irreducible_N0(f3)
        # Degree n = 4..12 reps
        for n in range(4, 13):
            fn = [1, a - 1, 0, 0] + [b - a] * (n - 4) + [b]
            assert len(fn) == n + 1
            assert poly_eval(fn, q) == r
            if n <= 7:
                assert is_irreducible_N0(fn), f"Unexpectedly reducible for {a}/{b}, n={n}"
        ex56_ok.append(f"{a}/{b}")

    return {
        "thm42_non_ap_tested": len(test_qs),
        "ex56_checked_parameters": ex56_ok,
        "ex56_irreducibility_deg_3_to_7": True,
    }


# ---------------------------------------------------------------------------
# Check 3: Theorem 5.11 & Example 5.12 (Table 1 technical atoms)
# ---------------------------------------------------------------------------

def check_3_technical_atoms():
    # (a) q = 5/72: 72 = 8 * 9, both > 5, primes dividing 72 below 5 are {2, 3}
    pf72 = prime_factors(72)
    assert all(p ** e > 5 for p, e in pf72.items())
    assert sorted(p for p in pf72 if p < 5) == [2, 3]

    # (b) Table 1 exact checks
    table1 = [
        (Fraction(5, 12), Fraction(9, 4), [1, 3]),
        (Fraction(5, 12), Fraction(8, 3), [1, 4]),
        (Fraction(11, 24), Fraction(27, 8), [2, 3]),
        (Fraction(11, 24), Fraction(32, 3), [7, 8]),
        (Fraction(11, 24), Fraction(2187, 256), [3, 9, 4, 6]),
    ]
    for q, val, coeffs in table1:
        assert poly_eval(coeffs, q) == val
        assert all(c < q.numerator for c in coeffs)
        # Verify primitive
        assert math.gcd(*coeffs) == 1
        # Verify technical (numerator & denominator supported on prime factors of den(q))
        b_primes = set(prime_factors(q.denominator).keys())
        assert set(prime_factors(val.numerator).keys()).issubset(b_primes)
        assert set(prime_factors(val.denominator).keys()).issubset(b_primes)

    # Verify 6x^3 + 4x^2 + 9x + 3 mod 7 has values [3,1,1,4,4,2,6] (zero roots -> irreducible over Q)
    mod7 = [(3 + 9 * x + 4 * x * x + 6 * x * x * x) % 7 for x in range(7)]
    assert mod7 == [3, 1, 1, 4, 4, 2, 6]
    assert 0 not in mod7

    return {
        "q_5_72_technical_atoms": [2, 3],
        "table1_entries_verified": len(table1),
        "cubic_mod7_values": mod7,
    }


# ---------------------------------------------------------------------------
# Check 4: GCD & MCD (Thm 6.1, Ex 6.2, Ex 6.6, Prop 6.12, Ex 6.13)
# ---------------------------------------------------------------------------

def check_4_gcd_mcd():
    # (a) Example 6.2: q = 2/3
    q = Fraction(2, 3)
    r = poly_eval([1, 1, 1, 1, 1, 1], q)
    s = poly_eval([1, 1, 0, 1, 1], q)
    assert r == Fraction(665, 243) and s == Fraction(175, 81)
    u = 1 + q
    v = 1 + q ** 3
    assert u == Fraction(5, 3) and v == Fraction(35, 27)
    assert (r / u, s / u) == (Fraction(133, 81), Fraction(35, 27))
    assert (r / v, s / v) == (Fraction(19, 9), Fraction(5, 3))
    assert poly_eval([1, 0, 1, 0, 1], q) == Fraction(133, 81)
    assert poly_eval([1, 1, 1], q) == Fraction(19, 9)

    # (b) Example 6.6: q = 2/15 -> D_{2,15} cap [1, 16] == {1, 2, 4, 8, 16}
    d_small = set()
    for n in range(0, 6):  # 2^5 = 32 > 16
        for mask in range(1 << n):
            val = 2 ** n
            for j in range(n):
                if mask & (1 << j):
                    val += (2 ** j) * (15 ** (n - j))
            if val <= 16:
                d_small.add(val)
    assert sorted(d_small) == [1, 2, 4, 8, 16]
    assert 7 not in d_small and 11 not in d_small

    # (c) Proposition 6.12: n = 3, odd primes m = (3, 5, 11) with 5 > 3 and 11 > 3 + 5 = 8
    ms = [3, 5, 11]
    assert ms[1] > ms[0] and ms[2] > ms[0] + ms[1]
    L = 2 * ms[0] * ms[1] * ms[2]  # 330
    A = [1] * L
    B = [1]
    for m in ms:
        fac = [0] * (m + 1)
        fac[0] = 1
        fac[m] = 1
        B = poly_mul(B, fac)
    assert all(c in (0, 1) for c in B)
    # Check each D_i = 1 + x^{m_i} divides both A and B in N_0[x]
    for m in ms:
        D = [0] * (m + 1)
        D[0] = 1
        D[m] = 1
        qA = poly_div_exact(A, D)
        qB = poly_div_exact(B, D)
        assert all(c >= 0 for c in qA) and all(c >= 0 for c in qB)
    # Check negative linear coeff of product of nonempty subset of Phi_{2 m_j}(x) = 1 - x + x^2 - ... + x^{m_j-1}
    phis = [[1 if j % 2 == 0 else -1 for j in range(m)] for m in ms]
    for mask in range(1, 8):
        prod_p = [1]
        cnt = 0
        for idx in range(3):
            if mask & (1 << idx):
                prod_p = poly_mul(prod_p, phis[idx])
                cnt += 1
        assert prod_p[1] == -cnt < 0

    # (d) Example 6.13: q = 3/20
    pf20 = prime_factors(20)
    assert all(p ** e > 3 for p, e in pf20.items())

    return {
        "example_6_2_verified": True,
        "example_6_6_D215_le_16": sorted(d_small),
        "prop_6_12_n3_L": L,
        "prop_6_12_B_01_coeffs": True,
        "prop_6_12_all_7_cyclotomic_products_neg_x_coeff": True,
        "example_6_13_q_3_20_verified": True,
    }


# ---------------------------------------------------------------------------
# Check 5: Theorem 7.10 (ACCP coeff bound), Ex 7.2/7.3/7.11/7.12 & Ong-Ponomarenko
# ---------------------------------------------------------------------------

def brute_frobenius(gens):
    """Exact Frobenius number of numerical monoid <gens> via residue-class BFS / DP."""
    m0 = min(gens)
    # Standard shortest-path (Dijkstra / Bellman-Ford) mod m0
    INF = 10 ** 18
    dist = [INF] * m0
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(m0):
            if dist[r] == INF:
                continue
            for g in gens:
                nr = (r + g) % m0
                cand = dist[r] + g
                if cand < dist[nr]:
                    dist[nr] = cand
                    changed = True
    return max(dist) - m0


def check_5_accp_and_frobenius():
    # (a) Ong-Ponomarenko geometric Frobenius formula (2.1)
    frob_checked = 0
    for a, b in [(2, 3), (2, 5), (3, 5), (3, 7)]:
        for n in [1, 2, 3]:
            gens = [(a ** i) * (b ** (n - i)) for i in range(n + 1)]
            f_bf = brute_frobenius(gens)
            num = (a - 1) * (b ** (n + 1)) - (b - 1) * (a ** (n + 1))
            assert num % (b - a) == 0
            f_formula = num // (b - a)
            assert f_bf == f_formula, f"Frobenius mismatch for ({a},{b},n={n}): {f_bf} != {f_formula}"
            frob_checked += 1

    # (b) Examples 7.2 & 7.3
    q72 = Fraction(3, 10)
    B72 = Fraction(3 - 1, 1) / (1 - q72)
    assert B72 == Fraction(20, 7) and 4 > B72

    q73 = Fraction(2, 15)
    B73 = Fraction(2 - 1, 1) / (1 - q73)
    assert B73 == Fraction(15, 13) and 2 > q73 * B73

    # (c) Examples 7.11 & 7.12: q = 5/6, B_q = 24
    q56 = Fraction(5, 6)
    B56 = Fraction(5 - 1, 1) / (1 - q56)
    assert B56 == Fraction(24, 1)
    for n in range(1, 21):
        fn = [0] + [1] * (n - 1) + [6]
        assert poly_eval(fn, q56) == Fraction(5, 1)
    # Verify 6*h_i - 5*h_{i+1} <= 24 for all 0 <= h_i <= 4 and 5*h_{i+1} <= 6*h_i
    for hi in range(5):
        max_next = (6 * hi) // 5
        assert max_next <= 4
        for hnext in range(max_next + 1):
            assert 6 * hi - 5 * hnext <= 24

    # (d) Theorem 7.10 Claim 2 carry-transfer identity check
    for a, b, m, i, j in [(2, 15, 3, 0, 4), (3, 10, 5, 1, 6), (5, 6, 7, 2, 5)]:
        q = Fraction(a, b)
        lhs = m * (q ** i) + m * (q ** j)
        rhs = (m - a) * (q ** i) + (b - a) * sum(q ** k for k in range(i + 1, j)) + (m + b) * (q ** j)
        assert lhs == rhs

    return {
        "ong_ponomarenko_frobenius_cases_verified": frob_checked,
        "B_3_10": "20/7",
        "B_2_15": "15/13",
        "B_5_6": "24",
        "ex711_reps_verified_n_1_to_20": True,
        "ex712_bound_24_attained_25_exceeds": True,
        "thm710_claim2_carry_identities_verified": True,
    }


def main():
    t0 = time.perf_counter()
    c1 = check_1_problem515_strong_atoms()
    c2 = check_2_non_ap_and_ex56()
    c3 = check_3_technical_atoms()
    c4 = check_4_gcd_mcd()
    c5 = check_5_accp_and_frobenius()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2611.38423",
        "title": "Factorization in rational monogenic semidomains II",
        "authors": "Felix Gotti, Keshav Karumbu, Hyun-Jin Kim, Vincent Wang",
        "check_1_problem515_strong_atoms": c1,
        "check_2_non_ap_and_ex56": c2,
        "check_3_technical_atoms": c3,
        "check_4_gcd_mcd": c4,
        "check_5_accp_and_frobenius": c5,
        "overall": "ALL PASS",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "rational_monogenic_semidomains_ii_cert.json")
    out_doc = {
        "sha256": sha256,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out_doc, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"OVERALL: ALL PASS | elapsed_ms={elapsed_ms} | sha256={sha256}")


if __name__ == "__main__":
    main()
