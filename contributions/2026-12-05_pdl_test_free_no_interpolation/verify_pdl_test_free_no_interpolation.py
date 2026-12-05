#!/usr/bin/env python3
"""Zero-float exact Kripke model & semilinear-length verifier for arXiv:2611.16759
(Propositional Dynamic Logic without tests does not have Craig Interpolation, Malvin Gattinger).
"""
import hashlib


def build_truncated_mg(K: int):
    """Build exact truncated Kripke model M_G up to chain depth K (Def. d:MG)."""
    states = ["m", "u"] + [f"w{i}" for i in range(K + 1)] + [f"v{i}" for i in range(K + 1)]
    adj: dict[str, set[str]] = {s: set() for s in states}
    # {m, u} complete 2-clique with self-loops
    for x in ("m", "u"):
        for y in ("m", "u"):
            adj[x].add(y)
    # w chain + (w_i -> u) for i > 0 + (u -> w_i) for all i >= 0
    for i in range(K + 1):
        adj["u"].add(f"w{i}")
        if i > 0:
            adj[f"w{i}"].add(f"w{i-1}")
            adj[f"w{i}"].add("u")
            adj[f"v{i}"].add(f"v{i-1}")
            adj[f"v{i}"].add("u")

    Vp = {"m"} | {f"w{i}" for i in range(K + 1)} | {f"v{i}" for i in range(K + 1)}
    Vq = {f"v{i}" for i in range(K + 1)}
    Vs = {"m", "u"}
    return states, adj, Vp, Vq, Vs


def reach_n(adj: dict[str, set[str]], start: str, steps: int) -> set[str]:
    cur = {start}
    for _ in range(steps):
        nxt: set[str] = set()
        for s in cur:
            nxt.update(adj[s])
        cur = nxt
    return cur


def reach_star(adj: dict[str, set[str]], start: str) -> set[str]:
    seen = {start}
    stack = [start]
    while stack:
        s = stack.pop()
        for t in adj[s]:
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact verification of Lemma l:modelSatGammaOneTwo & {a,p}-bisimulation Z & reachability table (l:depthEquiv)
    model_checks = 0
    for K in range(3, 10):
        states, adj, Vp, Vq, Vs = build_truncated_mg(K)
        # Verify m |= Gamma_1: s holds at m; every a*-reachable p&s state (only m) has a-succ and all a-succ in s
        assert "m" in Vs
        star_m = reach_star(adj, "m")
        for x in star_m:
            if x in Vp and x in Vs:
                assert len(adj[x]) >= 1 and adj[x] <= Vs
        # Verify each v_j |= Gamma_2 (j <= K):
        # q -> p globally; (<a>q -> q) globally; v_j can reach v_0 in Vq with no a-succ!
        for x in states:
            if x in Vq:
                assert x in Vp
            if adj[x] & Vq:
                assert x in Vq
        assert "v0" in Vq and len(adj["v0"]) == 0 and len(adj["w0"]) == 0
        for j in range(K + 1):
            assert "v0" in reach_star(adj, f"v{j}")
            model_checks += 1

        # Verify {a, p}-bisimulation Z = id u {(w_i, v_i)} (Lemma l:chainBisim)
        for i in range(K + 1):
            wi, vi = f"w{i}", f"v{i}"
            assert (wi in Vp) == (vi in Vp)
            # Forth/back matching under Z
            z_img_w = {s if not s.startswith("w") else f"v{s[1:]}" for s in adj[wi]}
            assert z_img_w == adj[vi]
            model_checks += 1

        # Verify exact n-step reachability table in Proof of Lemma l:depthEquiv for k = K
        all_w = {f"w{i}" for i in range(K + 1)}
        assert reach_n(adj, "m", 0) == {"m"}
        assert reach_n(adj, f"v{K}", 0) == {f"v{K}"}
        assert reach_n(adj, "m", 1) == {"m", "u"}
        assert reach_n(adj, f"v{K}", 1) == {"u", f"v{K-1}"}
        for n in range(2, K + 1):
            assert reach_n(adj, "m", n) == {"m", "u"} | all_w
            assert reach_n(adj, f"v{K}", n) == {"m", "u", f"v{K-n}"} | all_w
            model_checks += 1
        for n in range(K + 1, K + 4):
            assert reach_n(adj, "m", n) == {"m", "u"} | all_w
            assert reach_n(adj, f"v{K}", n) == {"m", "u"} | all_w
            model_checks += 1
    checks += model_checks
    lines.append(f"KRIPKE_MG_REACH_CHECKS={model_checks}")

    # 2. Execution-length sets L(alpha) up to bound M & period witness check (Remark after Fact l:testFreeSemiLinear)
    # Test that every non-empty length set L(alpha) of test-free 1-program AST cannot equal {0} or {0, 2}!
    def eval_L(prog, cap=12) -> set[int]:
        if prog == "a":
            return {1} if 1 <= cap else set()
        op, args = prog[0], prog[1:]
        if op == ";":
            la = eval_L(args[0], cap)
            lb = eval_L(args[1], cap)
            return {x + y for x in la for y in lb if x + y <= cap}
        if op == "|":
            return eval_L(args[0], cap) | eval_L(args[1], cap)
        if op == "*":
            la = eval_L(args[0], cap)
            res = {0}
            changed = True
            while changed:
                changed = False
                for x in list(res):
                    for y in la:
                        if x + y <= cap and (x + y) not in res:
                            res.add(x + y)
                            changed = True
            return res
        raise ValueError(prog)

    # Enumerate small test-free programs up to AST size and check L != {}, L != {0}, and if 0 in L then p*N <= L
    progs_d1 = ["a", ("*", "a")]
    progs_d2 = list(progs_d1)
    for x in progs_d1:
        for y in progs_d1:
            progs_d2.append((";", x, y))
            progs_d2.append(("|", x, y))
        progs_d2.append(("*", x))
    len_checks = 0
    for pr in progs_d2:
        L = eval_L(pr, cap=12)
        assert len(L) >= 1 and L != {0} and L != {0, 2}
        if 0 in L:
            pos_elems = [n for n in L if n > 0]
            assert len(pos_elems) >= 1
            p = min(pos_elems)
            assert all((m * p) in L for m in range(12 // p + 1))
        len_checks += 1
    checks += len_checks
    lines.append(f"SEMILINEAR_LEN_CHECKS={len_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
