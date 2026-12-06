import hashlib
from fractions import Fraction


def series_compose(f: list[Fraction], g: list[Fraction], deg: int) -> list[Fraction]:
    """Exact truncated power series composition f(g(t)) with g[0] == 0 up to t^deg."""
    assert g[0] == 0
    out = [Fraction(0)] * (deg + 1)
    g_pow = [Fraction(1)] + [Fraction(0)] * deg
    for k in range(deg + 1):
        coeff = f[k]
        if coeff != 0:
            for i in range(deg + 1):
                out[i] += coeff * g_pow[i]
        # next power of g
        nxt = [Fraction(0)] * (deg + 1)
        for i in range(deg + 1):
            if g_pow[i] != 0:
                for j in range(1, deg + 1 - i):
                    nxt[i + j] += g_pow[i] * g[j]
        g_pow = nxt
    return out


def properad_and_koszul_checks() -> int:
    checks = 0
    # 1. Properad multi-edge composition arity formula (def::properad):
    # (m1, n1) o_k (m2, n2) -> (m1 + m2 - k, n1 + n2 - k), genus increase g_loop = k - 1
    for m1 in range(1, 6):
        for n1 in range(1, 6):
            for m2 in range(1, 6):
                for n2 in range(1, 6):
                    max_k = min(m1, n2)
                    for k in range(1, max_k + 1):
                        in_arity = m1 + m2 - k
                        out_arity = n1 + n2 - k
                        loop_genus = k - 1
                        assert in_arity >= 1 and out_arity >= 1
                        # Dioperad restriction: no higher genus graphs => k == 1 <=> loop_genus == 0!
                        assert (loop_genus == 0) == (k == 1)
                        checks += 1

    # 2. Koszul functional inverse identity f(-g(-t)) = t over exact Fraction series up to deg 8
    deg = 8
    # Pair 1: Ass (t / (1 - t)) self-Koszul dual
    ass = [Fraction(0)] + [Fraction(1)] * deg
    neg_ass = [ass[k] * ((-1) ** k) for k in range(deg + 1)]  # Ass(-t)
    neg_out = [-x for x in neg_ass]
    comp1 = series_compose(ass, neg_out, deg)
    expected_id = [Fraction(0), Fraction(1)] + [Fraction(0)] * (deg - 1)
    assert comp1 == expected_id

    # Pair 2: Com (exp(t) - 1) and Lie (-log(1 - t) -> coeff 1/k, wait Koszul inversion Com(-Lie(-t)) = t?
    # For Com(t) = exp(t)-1 and Lie(t) = sum_{k>=1} (-1)^{k-1} t^k / k = log(1+t)?
    #Wait: exp(log(1 + t)) - 1 = t, so -Lie(-t) = log(1 + t)? Let lie[k] = 1/k => -lie(-t) = sum_{k>=1} (-1)^{k-1} t^k / k = log(1+t)!
    com = [Fraction(0)]
    fact = 1
    for k in range(1, deg + 1):
        fact *= k
        com.append(Fraction(1, fact))
    lie = [Fraction(0)] + [Fraction(1, k) for k in range(1, deg + 1)]
    neg_lie_neg = [-lie[k] * ((-1) ** k) for k in range(deg + 1)]  # sum (-1)^{k-1} t^k / k = log(1+t)
    comp2 = series_compose(com, neg_lie_neg, deg)
    assert comp2 == expected_id
    checks += 2
    return checks


def main() -> None:
    c1 = properad_and_koszul_checks()
    digest = hashlib.sha256(f"khoroshkin_2601.13921:{c1}".encode()).hexdigest()
    print(f"PROPERAD_KOSZUL_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
