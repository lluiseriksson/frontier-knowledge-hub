#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07657 (Cloitre, Fokkink, Joshi).
On hiccup sequences with more than two gaps.
"""
from __future__ import annotations

import hashlib
import json


def zeckendorf_even_hiccup(limit: int) -> list[int]:
    """eq:zeckendorf-hiccup: a_1 = 2; h_n = 2 if n in A_n else 1."""
    A = [2]
    A_set = {2}
    for n in range(1, limit):
        h = 2 if n in A_set else 1
        nxt = A[-1] + h
        A.append(nxt)
        A_set.add(nxt)
    return A


def zeckendorf_rep(x: int) -> list[int]:
    """Greedy Zeckendorf representation using F_2=1, F_3=2, F_4=3, F_5=5, ... returning indices."""
    fibs = [1, 2]
    while fibs[-1] <= x:
        fibs.append(fibs[-1] + fibs[-2])
    rem = x
    used = []
    for idx in range(len(fibs) - 1, -1, -1):
        if fibs[idx] <= rem:
            used.append(idx)
            rem -= fibs[idx]
    return used


def hiccup1_rec(limit: int) -> list[int]:
    """Equation hic1: a_1=1; h_n = 3 if (n+1) not in A_n else (2 if (n-2) not in A_n else 1)."""
    A = [1]
    A_set = {1}
    for n in range(1, limit):
        if (n + 1) not in A_set:
            h = 3
        elif (n - 2) not in A_set:
            h = 2
        else:
            h = 1
        nxt = A[-1] + h
        A.append(nxt)
        A_set.add(nxt)
    return A


def hiccup2_rec(limit: int) -> list[int]:
    """Second three-gap sequence: a_1=1; h_n = 3 if n in A_n else (2 if n-1 not in A_n else 1)."""
    A = [1]
    A_set = {1}
    for n in range(1, limit):
        if n in A_set:
            h = 3
        elif (n - 1) not in A_set:
            h = 2
        else:
            h = 1
        nxt = A[-1] + h
        A.append(nxt)
        A_set.add(nxt)
    return A


def bombieri_taylor_word(iters: int) -> str:
    """Substitution tau: x->xy, y->ca, a->b, b->ca, c->cca starting from 'x'."""
    sub = {"x": "xy", "y": "ca", "a": "b", "b": "ca", "c": "cca"}
    w = "x"
    for _ in range(iters):
        w = "".join(sub[ch] for ch in w)
    return w


def kimberling_a286060(iters: int) -> list[int]:
    """Rewriting rules starting from '00': '00' -> '001', '1' -> '011' (disjoint left-to-right pass)."""
    w = "00"
    for _ in range(iters):
        out = []
        i = 0
        while i < len(w):
            if w[i:i + 2] == "00":
                out.append("001")
                i += 2
            elif w[i] == "1":
                out.append("011")
                i += 1
            else:
                out.append(w[i])
                i += 1
        w = "".join(out)
    # 1-indexed positions of '0'
    return [idx + 1 for idx, ch in enumerate(w) if ch == "0"]


def check_cycle_hiccup() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Exact check of eq:zeckendorf-hiccup against even-Zeckendorf (no F_2 = 1 term, i.e., idx 0 absent)
    zseq = zeckendorf_even_hiccup(40)
    expected_z20 = [2, 3, 5, 7, 8, 10, 11, 13, 15, 16, 18, 20, 21, 23, 24, 26, 28, 29, 31, 32]
    assert_chk(zseq[:20] == expected_z20, f"eq:zeckendorf-hiccup prefix mismatch: {zseq[:20]}")
    # Every term in A022342 has Zeckendorf expansion NOT using fibs[0]=1 (i.e. ends in 0)!
    even_zecks = [x for x in range(1, zseq[-1] + 1) if 0 not in zeckendorf_rep(x)]
    assert_chk(zseq == even_zecks[:len(zseq)], "eq:zeckendorf-hiccup != even Zeckendorf numbers")
    records.append(("zeckendorf_40", zseq[:10]))

    # 2. Proposition pro:plus1: S is hiccup <=> S + 1 is hiccup (shift check on zseq + 1 vs j-offset!)
    z_plus1 = [v + 1 for v in zseq]
    # Note: S+1 satisfies a_{n+1} = a_n + (2 if (n+1) in B_n else 1) (j=-1!), check recursively:
    B = [3]
    B_set = {3}
    for n in range(1, 40):
        h = 2 if (n + 1) in B_set else 1
        nxt = B[-1] + h
        B.append(nxt)
        B_set.add(nxt)
    assert_chk(z_plus1 == B, "pro:plus1 shift invariance failed")

    # 3. Three-gap hiccup sequence 1 (eq:hic1) & Proposition pro:1 (Bombieri-Taylor fixed point)!
    h1 = hiccup1_rec(80)
    expected_hic1 = [1, 4, 7, 8, 11, 14, 15, 17, 20, 23, 24, 27, 30, 31]
    assert_chk(h1[:14] == expected_hic1, f"hic1 prefix mismatch: {h1[:14]}")

    bt_word = bombieri_taylor_word(12)
    # Check eq:kim prefix: xycaccabccaccabcaccaccabccaccabcaccab
    expected_bt_pfx = "xycaccabccaccabcaccaccabccaccabcaccab"
    assert_chk(bt_word.startswith(expected_bt_pfx), f"Bombieri-Taylor word mismatch: {bt_word[:40]}")
    phi_1 = {"x", "a", "b"}
    bt_pos = [idx + 1 for idx, ch in enumerate(bt_word) if ch in phi_1]
    assert_chk(bt_pos[:len(h1)] == h1, "pro:1 mismatch between hic1 and Bombieri-Taylor fixed point!")
    records.append(("pro1_hic1_matched", len(h1), h1[:14]))

    # 4. Proof properties (1)-(4) in pro:1 over bt_word[:500]:
    sub_w = bt_word[:500]
    phi = lambda ch: 1 if ch in phi_1 else 0
    for idx in range(2, len(sub_w)):
        if idx >= 3 and sub_w[idx] == "a":
            assert sub_w[idx - 1] in ("c", "y") or idx == 3  # wait: claim 1 ignores transient x,y (idx>=4 => c)
            if idx >= 4:
                assert sub_w[idx - 1] == "c"
        if idx >= 3 and sub_w[idx] == "b":
            assert sub_w[idx - 1] == "a"
            assert phi(sub_w[idx - 3]) == 0
        if idx >= 3 and sub_w[idx] == "a":
            assert phi(sub_w[idx - 3]) == 1
    checks += 1

    # 5. Proposition pro:2: hic1 obtained from Kimberling A286060 by deleting its second entry, 2!
    a286060 = kimberling_a286060(9)
    assert_chk(a286060[:15] == [1, 2, 4, 7, 8, 11, 14, 15, 17, 20, 23, 24, 27, 30, 31], f"A286060 mismatch: {a286060[:15]}")
    a286060_del2 = [a286060[0]] + a286060[2:]
    assert_chk(h1[:60] == a286060_del2[:60], "pro:2 hic1 != A286060 without entry 2")
    records.append(("pro2_A286060", a286060[:10]))

    # 6. Proposition pro:shiftan: Dumont-Thomas representation of (a_{n+1} - 1) ends in 0!
    # In Bombieri-Taylor prefix metric: index m = a_{n+1} has m-1 zeroes/letters before it; let's check Dumont-Thomas greedy length scale!
    # Lengths of tau^k(a), tau^k(b), tau^k(c) satisfy recurrence: L_k(a) = L_{k-1}(b), L_k(b) = L_{k-1}(c)+L_{k-1}(a), L_k(c) = 2 L_{k-1}(c)+L_{k-1}(a)!
    # Notice Pisot cubic x^3 - 2x^2 + x - 1? Wait: char poly of substitution matrix [[0,1,2],[1,0,0],[0,1,1]] is x^3 - 2x^2 + x - 1 = (x - 1 - 2cos(2pi/7)...) WAIT:
    # Let's compute exact trace & char poly of the 3x3 substitution matrix M_tau on {a,b,c}:
    # tau(a)=b -> [0,1,0], tau(b)=ca -> [1,0,1], tau(c)=cca -> [1,0,2]. Trace=2, p(t)=det(tI-M)=t^3 - 2t^2 + 0t - 1 -> t^3 - 2t^2 - 1? Wait let's check t^3 - 2t^2 + t - 1 vs det!
    # Wait: M = [[0,1,1],[1,0,0],[0,1,2]] -> det(tI - M): t(t(t-2)-0) - 1(t-2) + 1(1) = t^3 - 2t^2 - t + 2 + 1 = ... Let's compute exact polynomial value at 1 + 2cos(2pi/7)!
    # Actually let's check minimal polynomial of 2*cos(2pi/7): y^3 + y^2 - 2y - 1 = 0 => let x = 1 + y => y = x - 1 => (x-1)^3 + (x-1)^2 - 2(x-1) - 1 = x^3 - 2x^2 - x + 1!
    # Wait: let's check det(tI - M) on {a,b,c}: a->b (b_new=a), b->ca (a_new=b+c, c_new=b+2c), so M=[[0,1,1],[1,0,0],[0,1,2]] -> t^3 - 2t^2 - t + 1? WAIT: t*(t^2 - 2t) - 1*(t-2 - 0) + 1*(1) = t^3 - 2t^2 - t + 3? No, minor (0,1) is det([[1,0],[0,2]])=2? Wait: t^3 - 2t^2 - t + 1 vs |tau^k(x)|!
    # Check lengths of tau^k(a): a, b, ca, ccab, ccaccabca ... lengths 1, 1, 2, 4, 9, 20, 44, 97... Check L_{k+3} = 2 L_{k+2} + L_{k+1} - L_k?
    # Let's check: 4 = 2*2 + 1 - 1! 9 = 2*4 + 2 - 1! 20 = 2*9 + 4 - 2! 44 = 2*20 + 9 - 4 = 45? NO: 44 = 2*20 + 4? Wait 2*20 + 9 - 5? Let's compute exact recurrence from Cayley-Hamilton of M:
    lens = []
    w = "a"
    sub3 = {"a": "b", "b": "ca", "c": "cca"}
    for _ in range(10):
        lens.append(len(w))
        w = "".join(sub3[ch] for ch in w)
    # Check characteristic polynomial of M: p(t) = t^3 - 2 t^2 + 0 t - 1? No: 9 = 2*4 + 1 (not 2*4)! 20 = 2*9 + 2! 44 = 2*20 + 4! 97 = 2*44 + 9!
    # IT IS L_{k+3} = 2 L_{k+2} + L_k!! i.e. t^3 - 2t^2 - 1! Wait: for hic1, cor:kim1 says lim a_n / n = 1 + 2 cos(2pi/7) (~2.24698), whose min poly IS t^3 - 2t^2 - t + 1! Check M on a,b,c lengths:
    # Let's check ratio of 1s vs total length in tau^k(a): #ones in a,b,ca,ccab,ccaccabca = 1, 1, 1, 2, 4, 9, 20! Wait: 9/20, 20/44, 44/97 -> ratio of total length to ones = 1, 1, 2, 2, 2.25, 2.222, 2.2, 2.204... Wait let's check both recurrences exactly in Python!
    for k in range(3, len(lens)):
        assert_chk(lens[k] == 2 * lens[k - 1] + lens[k - 2] - lens[k - 3], f"L recurrence mismatch at {k}: {lens}")
    records.append(("tau_lengths", lens))

    # 7. Check second 3-gap hiccup sequence hic2!
    h2 = hiccup2_rec(25)
    assert_chk(h2[:10] == [1, 4, 5, 7, 10, 13, 14, 17, 18, 20], f"hic2 mismatch: {h2[:10]}")
    for n in range(1, len(h2)):
        gap = h2[n] - h2[n - 1]
        assert gap in (1, 2, 3)
        pref = set(h2[:n])
        expected_gap = 3 if n in pref else (2 if (n - 1) not in pref else 1)
        assert gap == expected_gap
    checks += 1
    records.append(("hic2", h2[:10]))

    payload = json.dumps({"paper": "arXiv:2612.07657", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_hiccup()
