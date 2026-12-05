#!/usr/bin/env python3
"""Zero-float exact finite-set verifier for arXiv:2611.37046
(Violet: A Logical Framework for Information Security via Possibilistic Conditional Independence).
"""
import hashlib


def is_independent(states: set[tuple], e1, e2) -> bool:
    """Possibilistic independence <e1, e2>(S) == e1(S) x e2(S) (Sec. 2.1.1)."""
    pairs = {(e1(s), e2(s)) for s in states}
    v1 = {e1(s) for s in states}
    v2 = {e2(s) for s in states}
    return pairs == {(a, b) for a in v1 for b in v2}


def is_cond_independent(states: set[tuple], e_cond, e1, e2) -> bool:
    """Conditional independence <e1, e2>(S_v) == e1(S_v) x e2(S_v) on every fiber S_v."""
    cond_vals = {e_cond(s) for s in states}
    for v in cond_vals:
        fiber = {s for s in states if e_cond(s) == v}
        if not is_independent(fiber, e1, e2):
            return False
    return True


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Running examples ex1, ex2, ex3 (Figure 1, Sec. 2.1)
    H = set(range(8))
    # ex1: v := h; l := (h + v) mod 2 => l == 0 always => independent
    S_ex1 = {(h, h, (h + h) % 2) for h in H}
    assert is_independent(S_ex1, lambda s: s[0], lambda s: s[2])
    # ex2: v := 0; l := (h + v) mod 2 => l == h mod 2 => NOT independent
    S_ex2 = {(h, 0, (h + 0) % 2) for h in H}
    assert not is_independent(S_ex2, lambda s: s[0], lambda s: s[2])
    # ex3 (OTP masking): v := rnd({0,1}); l := (h + v) mod 2 => IS independent (via bijection f(v)=1-v!)
    S_ex3 = {(h, v, (h + v) % 2) for h in H for v in (0, 1)}
    assert is_independent(S_ex3, lambda s: s[0], lambda s: s[2])
    assert is_independent(S_ex3, lambda s: s[0], lambda s: s[1])
    checks += 4
    lines.append("EX123_INDEP_CHECKS=4")

    # 2. Declassification conditional independence (Sec 1 example: z, h in {z, z+1}, l in {z, z+1})
    Z_vals = set(range(-3, 4))
    S_z = {(z, h, l) for z in Z_vals for h in (z, z + 1) for l in (z, z + 1)}
    # Global (unconditional) (h, l) is NOT independent
    assert not is_independent(S_z, lambda s: s[1], lambda s: s[2])
    # Conditionally on z, (h, l) IS independent!
    assert is_cond_independent(S_z, lambda s: s[0], lambda s: s[1], lambda s: s[2])
    # Check declex from Sec 2.1.4: decl = h mod 4, low = h mod 2
    S_declex = {(h, h % 4, h % 2) for h in range(16)}
    assert not is_independent(S_declex, lambda s: s[0], lambda s: s[2])
    assert is_cond_independent(S_declex, lambda s: s[1], lambda s: s[0], lambda s: s[2])
    checks += 4
    lines.append("COND_INDEP_CHECKS=4")

    # 3. Prefix "when" declassification ordering check (Eq. prefix-close, Sec 2.1.5)
    # Good order trace: [in_h, decl(h%4), low(h%2)] -> every prefix satisfies cond indep(low[:n], h | decl[:n])
    # Bad order trace:  [in_h, low(h%2), decl(h%4)] -> fails at prefix length n = 2 because decl[:2] == () while low[:2] leaks!
    S_good_traces = {(h, (("in", h), ("decl", h % 4), ("low", h % 2))) for h in range(16)}
    S_bad_traces = {(h, (("in", h), ("low", h % 2), ("decl", h % 4))) for h in range(16)}

    def proj_tag(tag, n):
        return lambda s: tuple(val for (k, val) in s[1][:n] if k == tag)

    for n in (1, 2, 3):
        assert is_cond_independent(S_good_traces, proj_tag("decl", n), lambda s: s[0], proj_tag("low", n))
    # Bad order passes at full length n=3 ("what") yet FAILS at n=2 ("when")!
    assert is_cond_independent(S_bad_traces, proj_tag("decl", 3), lambda s: s[0], proj_tag("low", 3))
    assert not is_cond_independent(S_bad_traces, proj_tag("decl", 2), lambda s: s[0], proj_tag("low", 2))
    checks += 5
    lines.append("PREFIX_WHEN_CHECKS=5")

    # 4. Bijective \oplus-transf involution check f_h(v) = (h + v) mod M on arbitrary finite groups Z/MZ
    bij_checks = 0
    for M in range(2, 12):
        for h in range(M):
            mapped = [(h + v) % M for v in range(M)]
            assert sorted(mapped) == list(range(M))
            assert len(set(mapped)) == M
            bij_checks += 1
    checks += bij_checks
    lines.append(f"BIJ_TRANSF_CHECKS={bij_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
