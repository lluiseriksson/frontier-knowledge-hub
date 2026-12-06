import hashlib
import json
import math
from fractions import Fraction


def egf_compose(f, g, deg):
    """Exact formal composition f(g(t)) for power series with g[0] == 0 up to t^deg."""
    assert g[0] == 0
    res = [Fraction(0)] * (deg + 1)
    g_pow = [Fraction(1)] + [Fraction(0)] * deg
    for k in range(deg + 1):
        fk = f[k]
        if fk != 0:
            for d in range(deg + 1):
                res[d] += fk * g_pow[d]
        if k < deg:
            nxt = [Fraction(0)] * (deg + 1)
            for i in range(deg + 1):
                if g_pow[i] == 0:
                    continue
                for j in range(1, deg + 1 - i):
                    nxt[i + j] += g_pow[i] * g[j]
            g_pow = nxt
    return res


def egf_compositional_inverse_neg(f, deg):
    """Given EGF f(t) = t + ..., solve f(-g(-t)) = t => g(t) = - f^{-1}(-t) coefficient by coefficient."""
    # Since -f^{-1}(-t) has f(-g(-t)) == t, let h(u) = f^{-1}(u) so f(h(u)) = u, then g(t) = -h(-t)!
    assert f[0] == 0 and f[1] == 1
    h = [Fraction(0)] * (deg + 1)
    h[1] = Fraction(1)
    for n in range(2, deg + 1):
        # Set h[n] = 0 temporarily, compute coeff of u^n in f(h(u)), negate!
        cur = egf_compose(f, h, n)
        h[n] = -cur[n]
    return [((-1) ** (k + 1)) * h[k] if k > 0 else Fraction(0) for k in range(deg + 1)]


def verify_koszul_operad_duality():
    checks = 0
    deg = 8

    # 1. (Com, Lie): dim Com(n) = 1 => E_Com(t) = e^t - 1; Koszul dual must give dim Lie(n) = (n-1)!
    e_com = [Fraction(0)] + [Fraction(1, math.factorial(n)) for n in range(1, deg + 1)]
    e_lie_computed = egf_compositional_inverse_neg(e_com, deg)
    for n in range(1, deg + 1):
        assert e_lie_computed[n] * math.factorial(n) == Fraction(math.factorial(n - 1))
        checks += 1

    # 2. (Ass, Ass) self-dual: dim Ass(n) = n! => E_Ass(t) = sum_{n>=1} t^n = t/(1-t)
    e_ass = [Fraction(0)] + [Fraction(1) for _ in range(1, deg + 1)]
    assert egf_compositional_inverse_neg(e_ass, deg) == e_ass
    checks += 1

    # 3. (Perm, PreLie) Koszul pair: dim Perm(n) = n => E_Perm(t) = t * e^t;
    # Koszul dual must recover Cayley labeled rooted trees dim PreLie(n) = n^{n-1}!!
    e_perm = [Fraction(0)] + [Fraction(n, math.factorial(n)) for n in range(1, deg + 1)]
    e_prelie = egf_compositional_inverse_neg(e_perm, deg)
    for n in range(1, deg + 1):
        assert e_prelie[n] * math.factorial(n) == Fraction(n ** (n - 1))
        checks += 1

    # 4. Non-symmetric binary Magma operad (thm:postl homology of ComTriAss poset):
    # dim Mag(n) = Catalan(n - 1) = binom(2n-2, n-1)/n, satisfying functional eq y = t + y^2!
    y = [Fraction(0)] * (deg + 1)
    for n in range(1, deg + 1):
        cat = math.comb(2 * (n - 1), n - 1) // n
        y[n] = Fraction(cat)
    y_sq = [sum(y[i] * y[n - i] for i in range(n + 1)) for n in range(deg + 1)]
    for n in range(1, deg + 1):
        assert y[n] == (Fraction(1) if n == 1 else Fraction(0)) + y_sq[n]
        checks += 1
    return checks


def main():
    total = verify_koszul_operad_duality()
    payload = {"cycle": 1008, "arxiv": "2510.23547", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
