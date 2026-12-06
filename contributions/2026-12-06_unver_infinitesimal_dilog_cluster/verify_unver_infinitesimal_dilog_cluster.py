from fractions import Fraction
import hashlib
import json


# Dual number element (s, u) representing s + u*t in R_2 = R[t]/(t^2)
def d_add(a, b, mod=None):
    if mod is None:
        return (a[0] + b[0], a[1] + b[1])
    return ((a[0] + b[0]) % mod, (a[1] + b[1]) % mod)


def d_sub(a, b, mod=None):
    if mod is None:
        return (a[0] - b[0], a[1] - b[1])
    return ((a[0] - b[0]) % mod, (a[1] - b[1]) % mod)


def d_mul(a, b, mod=None):
    s = a[0] * b[0]
    u = a[0] * b[1] + a[1] * b[0]
    return (s % mod, u % mod) if mod is not None else (s, u)


def d_inv(a, mod=None):
    s, u = a
    if mod is None:
        inv_s = Fraction(1) / s
        return (inv_s, -u * inv_s * inv_s)
    inv_s = pow(s, mod - 2, mod)
    return (inv_s, (-u * inv_s * inv_s) % mod)


def d_div(a, b, mod=None):
    return d_mul(a, d_inv(b, mod=mod), mod=mod)


def li_2_3_q(z):
    # Equation (line 200): li_{2,3}(s + u*t) = -u^3 / (2 * s^2 * (s - 1)^2)
    s, u = z
    denom = Fraction(2) * (s * s) * ((s - Fraction(1)) ** 2)
    return -(u ** 3) / denom


def pound_1_fp(s, p):
    # Equation (line 416): \pounds_1(s) = sum_{1 <= i < p} s^i / i mod p
    tot = 0
    s_pow = s % p
    for i in range(1, p):
        tot = (tot + s_pow * pow(i, p - 2, p)) % p
        s_pow = (s_pow * s) % p
    return tot


def li_2_fp(z, p):
    # Lines 418-419: li_2^{(p)}(s + alpha*t) = (alpha / (s*(1-s)))^p * \pounds_1(s)
    # Note Fermat over F_p fixes s^p = s ONLY over prime field F_p, exact arithmetic uses alpha^p/(s(1-s))^p = (alpha / (s*(1-s))) % p
    s, alpha = z
    s = s % p
    alpha = alpha % p
    denom = (s * ((1 - s) % p)) % p
    y_bar = (alpha * pow(denom, p - 2, p)) % p
    return (pow(y_bar, p, p) * pound_1_fp(s, p)) % p


def mutate_a2_y(y1, y2, dir_idx, mod=None):
    # Standard Type A_2 Y-pattern with skew matrix B = [[0, 1], [-1, 0]]?
    # Wait: after mutation at 1 in B = [[0, 1], [-1, 0]], B' = -B = [[0, -1], [1, 0]],
    # and alternating mutation 1, 2, 1, 2, 1 produces Y-period 5!
    # Check signs: at step j (even -> mutate 1 in [[0,1],[-1,0]], or odd -> mutate 2 in [[0,-1],[1,0]]):
    # Wait: in Fomin-Zelevinsky Y-mutation at k with B_{jk}:
    # y'_k = y_k^{-1}; for j != k, y'_j = y_j * (1 + y_k)^{B_{kj}}? Let's verify 5-period explicitly!
    # Rule: y'_k = y_k^{-1}; if B[k][j] > 0: y'_j = y_j * (1 + y_k^{-1})^{-B[k][j]} = y_j * y_k / (1 + y_k),
    # OR Fomin-Zelevinsky formula: y'_j = y_j * (1 + y_k^{sgn(B_{kj})})^{B_{kj}}:
    # When B[1][2] = 1: y'_2 = y_2 * (1 + y_1).
    # Then B' = -B has B'[2][1] = 1 (since b'_{21} = -b_{21} = 1)!
    # Wait: every step in {1, 2, 1, 2, 1} flips B -> -B, so mutating 1 on [[0,1],[-1,0]] uses b_{12}=1 => y'_2 = y_2*(1+y_1);
    # mutating 2 on [[0,-1],[1,0]] uses b'_{21}=1 => y'_1 = y_1*(1+y_2)!
    one = (Fraction(1), Fraction(0)) if mod is None else (1, 0)
    if dir_idx == 0:
        ny1 = d_inv(y1, mod=mod)
        ny2 = d_mul(y2, d_add(one, y1, mod=mod), mod=mod)
    else:
        ny2 = d_inv(y2, mod=mod)
        ny1 = d_mul(y1, d_add(one, y2, mod=mod), mod=mod)
    return ny1, ny2


def check_cluster_a2_zero_char():
    # Verify Theorem theorem-0-identity AND Type A_2 5-cycle periodicity in Q[t]/(t^2)
    checks = 0
    seeds = [
        ((Fraction(2), Fraction(1)), (Fraction(3), Fraction(1))),
        ((Fraction(3), Fraction(-2)), (Fraction(5), Fraction(4))),
        ((Fraction(1, 2), Fraction(3, 5)), (Fraction(2, 3), Fraction(-1, 7))),
    ]
    for y1, y2 in seeds:
        cur1, cur2 = y1, y2
        pivots = []
        for j in range(5):
            r = j % 2
            pivots.append(cur1 if r == 0 else cur2)
            cur1, cur2 = mutate_a2_y(cur1, cur2, r)
        # Verify Type A_2 cluster period of order 5: (cur1, cur2) == (y2, y1) (nu = transposition (1 2))!
        assert cur1 == y2 and cur2 == y1
        # Verify sum_{j=0}^4 li_{2,3}(-pivot_j) == 0 EXACTLY!
        total_li = Fraction(0)
        for piv in pivots:
            neg_piv = (-piv[0], -piv[1])
            total_li += li_2_3_q(neg_piv)
        assert total_li == Fraction(0)
        checks += 1
    # Also check pentagon relation (eq. (pentagon)) for generic a, b in Q_2^\flat
    pent_cases = [
        ((Fraction(2), Fraction(1)), (Fraction(5), Fraction(-1))),
        ((Fraction(3, 4), Fraction(2)), (Fraction(7, 5), Fraction(3))),
    ]
    one = (Fraction(1), Fraction(0))
    for a, b in pent_cases:
        inv_a = d_inv(a)
        inv_b = d_inv(b)
        t1 = a
        t2 = b
        t3 = d_div(b, a)
        t4 = d_div(d_sub(one, inv_a), d_sub(one, inv_b))
        t5 = d_div(d_sub(one, a), d_sub(one, b))
        pent_sum = li_2_3_q(t1) - li_2_3_q(t2) + li_2_3_q(t3) - li_2_3_q(t4) + li_2_3_q(t5)
        assert pent_sum == Fraction(0)
        checks += 1
    return checks


def check_cluster_a2_char_p():
    # Verify Theorem theorem-p for Kontsevich 1.5-logarithm li_2^{(p)} over F_p[t]/(t^2)!
    checks = 0
    for p in (5, 7, 11, 13):
        # Also verify Kontsevich's functional equation \pounds_1(x) = \pounds_1(1 - x) mod p!
        for x in range(2, p - 1):
            assert pound_1_fp(x, p) == pound_1_fp((1 - x) % p, p)
            checks += 1
        # Test Type A_2 5-cycle cluster mutations over F_p[t]/(t^2) where all denominators != 0 mod p
        for s1 in range(2, min(p - 1, 6)):
            for s2 in range(2, min(p - 1, 6)):
                if (1 + s1) % p == 0 or (1 + s2) % p == 0 or (1 + s1 + s2) % p == 0 or (1 + s1 + s1 * s2) % p == 0:
                    continue
                y1, y2 = (s1, 1), (s2, 2 % p)
                cur1, cur2 = y1, y2
                pivots = []
                valid = True
                for j in range(5):
                    r = j % 2
                    piv = cur1 if r == 0 else cur2
                    # need -piv and 1+piv nonzero mod p
                    if piv[0] % p == 0 or (1 + piv[0]) % p == 0:
                        valid = False
                        break
                    pivots.append(piv)
                    cur1, cur2 = mutate_a2_y(cur1, cur2, r, mod=p)
                if not valid:
                    continue
                assert cur1 == y2 and cur2 == y1
                tot_p = 0
                for piv in pivots:
                    neg_piv = ((-piv[0]) % p, (-piv[1]) % p)
                    tot_p = (tot_p + li_2_fp(neg_piv, p)) % p
                assert tot_p == 0
                checks += 1
    return checks


def main():
    c1 = check_cluster_a2_zero_char()
    c2 = check_cluster_a2_char_p()
    total = c1 + c2
    payload = {
        "arxiv_id": "2510.00016",
        "cycle": 1044,
        "char0_cluster_checks": c1,
        "char_p_kontsevich_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
