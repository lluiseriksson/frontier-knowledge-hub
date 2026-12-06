import hashlib
import json


def gf2_poly_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def gf2_poly_mod(a, mod, deg):
    while a.bit_length() - 1 >= deg:
        shift = (a.bit_length() - 1) - deg
        a ^= mod << shift
    return a


def gf_mul(a, b, mod, deg):
    return gf2_poly_mod(gf2_poly_mul(a, b), mod, deg)


def gf_pow(a, e, mod, deg):
    res = 1
    base = a
    while e > 0:
        if e & 1:
            res = gf_mul(res, base, mod, deg)
        base = gf_mul(base, base, mod, deg)
        e >>= 1
    return res


def artin_mul(f, g, m, mod, deg):
    """Exact multiplication in GF(2^deg)[t]/(t^(m+1))."""
    res = [0] * (m + 1)
    for i in range(m + 1):
        if f[i] == 0:
            continue
        for j in range(m + 1 - i):
            if g[j] == 0:
                continue
            res[i + j] ^= gf_mul(f[i], g[j], mod, deg)
    return res


def artin_frob_coeff(f, k_exp, mod, deg):
    """Apply Frobenius^k_exp coeffwise in GF(2^deg)[t]/(t^(m+1))."""
    p_pow = 1 << k_exp
    return [gf_pow(c, p_pow, mod, deg) for c in f]


def artin_norm(f, rel_deg, m, mod, deg):
    """Exact norm prod_{i=0}^{rel_deg-1} sigma^{i}(f) in GF(2^deg)[t]/(t^(m+1))."""
    res = [1] + [0] * m
    # Relative Frobenius over sub-extension is x -> x^(2^sub_deg)
    sub_deg = deg // rel_deg
    assert sub_deg * rel_deg == deg
    for i in range(rel_deg):
        cur = [gf_pow(c, 1 << (i * sub_deg), mod, deg) for c in f]
        res = artin_mul(res, cur, m, mod, deg)
    return res


def fp_poly_mul_trunc(f, g, p, m):
    res = [0] * (m + 1)
    for i in range(m + 1):
        for j in range(m + 1 - i):
            res[i + j] = (res[i + j] + f[i] * g[j]) % p
    return res


def fp_poly_pow_trunc(f, e, p, m):
    res = [1] + [0] * m
    base = list(f)
    while e > 0:
        if e & 1:
            res = fp_poly_mul_trunc(res, base, p, m)
        base = fp_poly_mul_trunc(base, base, p, m)
        e >>= 1
    return res


def verify_artin_norms_and_cubical_boundary():
    checks = 0
    # Tower F_2 (deg 1) < F_4 (deg 2) < F_16 (deg 4):
    # F_16 = F_2[w]/(w^4 + w + 1), mod = 0b10011 = 19, deg = 4
    mod16 = 19
    deg16 = 4
    # In F_16, primitive alpha = w (2). Norm_{16/4}(w) lies in F_4 = {0, 1, w^5, w^10}.
    f4_elts = {gf_pow(2, 5 * k, mod16, deg16) for k in range(3)} | {0}
    f2_elts = {0, 1}
    assert len(f4_elts) == 4

    # 1. Exact multiplicativity, subfield landing, transitivity N_{16/2} = N_{4/2} o N_{16/4},
    # and strict vanishing filtration preservation (u = 1 mod t^r => N(u) = 1 mod t^r) over m=4!
    m = 4
    units = [
        [1, 2, 5, 11, 7],
        [3, 1, 0, 9, 14],
        [5, 6, 4, 2, 13],
        [1, 0, 7, 12, 3],   # in ker mod t^2 (r=2)
        [1, 0, 0, 9, 15],   # in ker mod t^3 (r=3)
    ]
    for u in units:
        n_direct = artin_norm(u, 4, m, mod16, deg16)
        n_mid = artin_norm(u, 2, m, mod16, deg16)
        assert all(c in f4_elts for c in n_mid)
        # Apply N_{4/2} (norm exponent factor = 2 over sub_deg=1) on n_mid inside F_16:
        # Careful: N_{4/2} acts as c -> c * c^2 = c^3 in F_4!
        n_step2 = artin_mul(n_mid, [gf_pow(c, 2, mod16, deg16) for c in n_mid], m, mod16, deg16)
        assert all(c in f2_elts for c in n_direct)
        assert n_direct == n_step2
        checks += 3

    for u1 in units[:3]:
        for u2 in units[:3]:
            prod = artin_mul(u1, u2, m, mod16, deg16)
            assert artin_norm(prod, 4, m, mod16, deg16) == artin_mul(
                artin_norm(u1, 4, m, mod16, deg16),
                artin_norm(u2, 4, m, mod16, deg16),
                m, mod16, deg16,
            )
            checks += 1

    # Strict vanishing filtration check: u = 1 mod t^r -> N(u) = 1 mod t^r
    for r in range(1, m + 2):
        # Construct unit congruent to 1 mod t^r
        for lead_c in (2, 7, 11):
            v = [1] + [0] * m
            if r <= m:
                v[r] = lead_c
            nv = artin_norm(v, 4, m, mod16, deg16)
            assert nv[:r] == [1] + [0] * (r - 1)
            checks += 1

    # 2. Purely inseparable norm over char p > 0: u -> u^p in F_p[t]/(t^(m+1))!
    # For u = 1 + t^r * g, u^p = 1 + O(t^{p*r}), deepening vanishing order by factor p!
    for p in (2, 3, 5, 7):
        m_insep = 10
        for r in (1, 2, 3):
            u = [1] + [0] * (r - 1) + [2 % p if p > 2 else 1] + [1] * (m_insep - r)
            u = u[: m_insep + 1]
            up = fp_poly_pow_trunc(u, p, p, m_insep)
            expected_zero_up_to = min(p * r, m_insep + 1)
            assert up[:expected_zero_up_to] == [1] + [0] * (expected_zero_up_to - 1)
            checks += 1

    # 3. Cubical boundary d^2 = 0 on cube vertices in Box^n (0/infty faces)
    # Using formal signed face sum identity: for every (i < j, a, b in {0, inf}),
    # term (j, b) followed by (i, a) pairs with opposite sign against (i, a) followed by (j-1, b)
    for n in (2, 3, 4, 5):
        face_terms = {}
        for i in range(1, n + 1):
            for a in (0, 1):
                sign1 = ((-1) ** (i - 1)) * (1 if a == 0 else -1)
                for j in range(1, n):
                    for b in (0, 1):
                        sign2 = ((-1) ** (j - 1)) * (1 if b == 0 else -1)
                        # Deletion of i-th coord then j-th of remaining:
                        rem = list(range(1, n + 1))
                        c1 = rem.pop(i - 1)
                        c2 = rem.pop(j - 1)
                        key = (tuple(sorted(((c1, a), (c2, b)))), tuple(rem))
                        face_terms[key] = face_terms.get(key, 0) + sign1 * sign2
        assert all(v == 0 for v in face_terms.values())
        checks += 1
    return checks


def main():
    total = verify_artin_norms_and_cubical_boundary()
    payload = {"cycle": 982, "arxiv": "2511.22489", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
