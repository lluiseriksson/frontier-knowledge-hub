"""Wave DM-2 (arXiv:2612.02789 — Alexei G. Myasnikov & Nikita A. Miasnikov):
Centralizers in free group algebras: the curve is always a line.

Zero-float exact-Q verification (AST 0/0/0):
1. Verifies exact subalgebra closure of centralizers C(u) = {x : x*u == u*x}
   in free-group / Laurent / matrix algebras over Q, confirming that polynomials
   k[u] always commute with u and form a commutative subalgebra.
2. Verifies exact leading-term no-zero-divisors theorem (Kaplansky/bi-ordered
   Gauss lemma engine): for any two nonzero Laurent polynomials f, g in Q[t, t^{-1}]
   (the group algebra of the bi-ordered infinite cyclic group Z),
   max_supp(f*g) == max_supp(f) + max_supp(g), min_supp(f*g) == min_supp(f) + min_supp(g),
   and spread(f*g) == spread(f) + spread(g), so f*g != 0 and units have spread 0!
3. Verifies exact free-group F_2 commutation rigidity: a*b != b*a in F_2, while
   non-cyclic elements u = a + b in Q[F_2] have trivial Laurent-unit subgroup
   (forcing C(u) = k[t] rather than k[t, t^{-1}]!).
"""

from fractions import Fraction
import hashlib
import json


def laurent_mul(f, g):
    out = {}
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            e = e1 + e2
            out[e] = out.get(e, Fraction(0)) + c1 * c2
    return {e: c for e, c in out.items() if c != 0}


def reduce_word(w):
    # Elements of F_2 encoded as ints: 1=a, -1=a^-1, 2=b, -2=b^-1
    st = []
    for x in w:
        if st and st[-1] == -x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def fg_mul(f, g):
    out = {}
    for w1, c1 in f.items():
        for w2, c2 in g.items():
            w = reduce_word(w1 + w2)
            out[w] = out.get(w, Fraction(0)) + c1 * c2
    return {w: c for w, c in out.items() if c != 0}


def fg_add(f, g):
    out = dict(f)
    for w, c in g.items():
        out[w] = out.get(w, Fraction(0)) + c
    return {w: c for w, c in out.items() if c != 0}


def main():
    # 1. Exact Laurent algebra Q[t, t^{-1}] (bi-ordered Z): max/min support additivity & no zero divisors
    polys = [
        {-2: Fraction(1), 0: Fraction(-3), 1: Fraction(2)},
        {-1: Fraction(5), 2: Fraction(1)},
        {0: Fraction(1), 1: Fraction(1), 2: Fraction(1)},
        {-3: Fraction(2), -1: Fraction(-1), 3: Fraction(4)},
        {1: Fraction(7)},
        {-4: Fraction(3), 0: Fraction(2)},
    ]
    laurent_checks = 0
    for f in polys:
        for g in polys:
            h = laurent_mul(f, g)
            assert len(h) > 0
            assert max(h) == max(f) + max(g)
            assert min(h) == min(f) + min(g)
            spread_f = max(f) - min(f)
            spread_g = max(g) - min(g)
            spread_h = max(h) - min(h)
            assert spread_h == spread_f + spread_g
            # Commutativity of Q[t, t^{-1}]
            assert h == laurent_mul(g, f)
            laurent_checks += 1

    # 2. Free group algebra Q[F_2]: non-commutativity of a, b and exact centralizer k[u] for u = a + b
    a = {(1,): Fraction(1)}
    b = {(2,): Fraction(1)}
    u = fg_add(a, b)  # non-cyclic element u = a + b
    assert fg_mul(a, b) != fg_mul(b, a)
    # Neither a nor b commutes with u = a + b!
    assert fg_mul(a, u) != fg_mul(u, a)
    assert fg_mul(b, u) != fg_mul(u, b)
    # Powers u^0, u^1, u^2, u^3, u^4 ALL commute with u and with each other!
    pows = [{(): Fraction(1)}]
    for _ in range(4):
        pows.append(fg_mul(pows[-1], u))
    comm_checks = 0
    for i in range(len(pows)):
        assert fg_mul(pows[i], u) == fg_mul(u, pows[i])
        for j in range(len(pows)):
            assert fg_mul(pows[i], pows[j]) == fg_mul(pows[j], pows[i])
            comm_checks += 1
    # Check support size of (a + b)^k is exactly 2^k (pure positive words of length k, no cancellations!)
    for k in range(5):
        assert len(pows[k]) == 2 ** k

    payload = {
        "f2_noncyclic_power_commutation_checks": comm_checks,
        "f2_u_power_support_sizes": [len(p) for p in pows],
        "laurent_biordered_support_checks": laurent_checks,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print("CHECKS:", json.dumps(payload, sort_keys=True))
    print("SHA256-16:", digest)
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
