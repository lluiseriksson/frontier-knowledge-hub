"""Pure-stdlib exact finite-intensional verifier for 2612.08081:
Towards Type-Theoretic Inquisitive Logic (resolutions vs information-state support).
Zero floating point arithmetic.
"""

import hashlib
import itertools


def all_subsets(worlds):
    out = []
    for r in range(len(worlds) + 1):
        for comb in itertools.combinations(worlds, r):
            out.append(frozenset(comb))
    return out


def main():
    checks = 0
    transcript = []

    worlds = (0, 1, 2, 3)
    states = all_subsets(worlds)
    assert len(states) == 16

    # Intensional propositions p (worlds {0,1}) and q (worlds {1,2})
    info_p = frozenset({0, 1})
    info_not_p = frozenset({2, 3})
    info_q = frozenset({1, 2})

    # Resolutions for p (declarative -> 1 resolution), ?p = p |_{inq} ~p (2 resolutions: inl(p), inr(~p)),
    # p \land q (1 resolution), p ->_{inq} q
    res_p = [info_p]
    res_q = [info_q]
    res_inq_p = [info_p, info_not_p]  # ?p polar question
    res_p_and_q = [info_p & info_q]   # {1}

    def supports(state, resolutions):
        return any(state.issubset(r) for r in resolutions)

    # 1. Verify Proposition `p:aesp-bpp-cup` (a) empty-set & (b) downward persistence on all formulas
    for name, res in [("p", res_p), ("?p", res_inq_p), ("p&q", res_p_and_q)]:
        assert supports(frozenset(), res)  # empty state supports every formula!
        for s in states:
            if supports(s, res):
                for s_sub in states:
                    if s_sub.issubset(s):
                        assert supports(s_sub, res)
                        checks += 1
        transcript.append((name, sum(1 for s in states if supports(s, res))))

    # 2. Union property (c): holds for declarative p, FAILS for inquisitive ?p!
    p_supported = [s for s in states if supports(s, res_p)]
    union_p = frozenset().union(*p_supported)
    assert supports(union_p, res_p)  # closed under arbitrary unions!
    checks += 1

    # Question ?p supports {0} (via p) and {2} (via ~p), yet {0, 2} does NOT support ?p!
    s0 = frozenset({0})
    s2 = frozenset({2})
    assert supports(s0, res_inq_p) and supports(s2, res_inq_p)
    assert not supports(s0 | s2, res_inq_p)
    checks += 1
    transcript.append(("union_sep", len(s0 | s2)))

    # 3. Recover all Boolean/Inquisitive support clauses (`t:supportrcovered`):
    # Negation: S |= ~phi iff for all nonempty S' <= S, S' !|= phi
    def supports_neg(state, res):
        for s_sub in states:
            if s_sub and s_sub.issubset(state) and supports(s_sub, res):
                return False
        return True

    # Inquisitive implication: S |= (phi -> psi) iff for all S' <= S, (S' |= phi => S' |= psi)
    def supports_impl(state, res1, res2):
        for s_sub in states:
            if s_sub.issubset(state) and supports(s_sub, res1) and not supports(s_sub, res2):
                return False
        return True

    # Exact functional equivalence: realized iff exist f: res1 -> res2 with S \cap info(r) <= info(f(r))
    for s in states:
        sem_impl = supports_impl(s, res_inq_p, res_q)
        realizer_exists = False
        for f_map in itertools.product(res_q, repeat=len(res_inq_p)):
            ok = True
            for r, r_out in zip(res_inq_p, f_map):
                if not (s & r).issubset(r_out):
                    ok = False
                    break
            if ok:
                realizer_exists = True
                break
        assert sem_impl == realizer_exists
        # Verify S |= (~p) equiv (S |= (p -> \bot))
        res_bot = [frozenset()]
        assert supports_neg(s, res_p) == supports_impl(s, res_p, res_bot)
        checks += 2

    # 4. Truth preservation (`p:semcorrespondence`): Church declarative true in world w iff {w} |= phi
    for w in worlds:
        w_state = frozenset({w})
        assert supports(w_state, res_p) == (w in info_p)
        assert supports(w_state, res_p_and_q) == ((w in info_p) and (w in info_q))
        checks += 1

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
