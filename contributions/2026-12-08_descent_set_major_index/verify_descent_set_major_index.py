#!/usr/bin/env python3
"""Exact combinatorics & exhaustive permutation verifier for arXiv:2612.10924:
Descent-set refinements of two major-index conjectures (Ziyi Yang & Feng Zhao).
"""

from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json

checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"Check failed: {name} ({detail})")


def des(perm):
    return tuple(i + 1 for i in range(len(perm) - 1) if perm[i] > perm[i + 1])


def inv_perm(perm):
    res = [0] * len(perm)
    for idx, val in enumerate(perm):
        res[val - 1] = idx + 1
    return tuple(res)


def ides(perm):
    return des(inv_perm(perm))


def rev_perm(perm):
    return tuple(reversed(perm))


def comp_perm(perm):
    n = len(perm)
    return tuple(n + 1 - x for x in perm)


def avoids(perm, pat):
    m = len(pat)
    if len(perm) < m:
        return True
    # Determine relative order of pat
    pat_order = tuple(sorted(range(m), key=lambda i: pat[i]))
    # Backtracking pattern search
    n = len(perm)

    def bt(start, chosen):
        k = len(chosen)
        if k == m:
            # check standardization matches pat
            for a in range(m):
                for b in range(a + 1, m):
                    if (chosen[a] < chosen[b]) != (pat[a] < pat[b]):
                        return False
            return True
        need = m - k
        for pos in range(start, n - need + 1):
            val = perm[pos]
            ok = True
            for prev_idx, prev_val in enumerate(chosen):
                if (prev_val < val) != (pat[prev_idx] < pat[k]):
                    ok = False
                    break
            if ok and bt(pos + 1, chosen + (val,)):
                return True
        return False

    return not bt(0, ())


def pat_A(p, q):
    # iota_p (+) delta_q = 1..p, (p+q)..(p+1)
    return tuple(range(1, p + 1)) + tuple(range(p + q, p, -1))


def pat_B(p, q):
    # iota_{p+1} (-) delta_{q-1} = q..(p+q), (q-1)..1
    return tuple(range(q, p + q + 1)) + tuple(range(q - 1, 0, -1))


def pat_C(p, q):
    # delta_{p+1} (+) iota_{q-1} = B_{p,q}^c = (p+1)..1, (p+2)..(p+q)
    return tuple(range(p + 1, 0, -1)) + tuple(range(p + 2, p + q + 1))


def main():
    # 1. Verify pattern family definitions & symmetries: A_{1,2} = 132, B_{1,2} = 231, (2,3) = (12543, 34521)
    check(
        "pattern_concrete_witnesses",
        pat_A(1, 2) == (1, 3, 2)
        and pat_B(1, 2) == (2, 3, 1)
        and pat_A(2, 3) == (1, 2, 5, 4, 3)
        and pat_B(2, 3) == (3, 4, 5, 2, 1)
        and pat_C(2, 3) == (3, 2, 1, 4, 5)
        and comp_perm(pat_B(2, 3)) == pat_C(2, 3)
        and rev_perm(pat_A(2, 3)) == pat_B(2, 3),
    )

    # 2. Lemma 2.3 Example 2.2 check: alpha = beta = (1, 2, 2), M = [[0,1,0],[1,0,1],[0,1,1]], pi = 21435
    # E_+(M) = 21435 with Des={1,3} <= P={1,3}, IDes={1,3} <= Q={1,3}
    # E_-(M) = 35142 with Des={2,4} >= U\P={2,4}, IDes={2,4} >= U\Q={2,4}
    pi_ex = (2, 1, 4, 3, 5)
    pi_minus = (3, 5, 1, 4, 2)
    check(
        "lemma_2_3_example_2_2_readings",
        des(pi_ex) == (1, 3)
        and ides(pi_ex) == (1, 3)
        and des(pi_minus) == (2, 4)
        and ides(pi_minus) == (2, 4),
    )

    # 3. Exhaustive Verification of Theorem 1.1 & Dahlberg Reciprocity on S_n for n = 4..6!
    # Check both (p, q) = (1, 2), (2, 2), (1, 3) AND the first previously open case (2, 3) = (12543, 34521) on n=5, 6!
    test_cases = [(4, 1, 2), (5, 1, 2), (5, 2, 2), (5, 1, 3), (5, 2, 3), (6, 2, 3)]
    for n, p, q in test_cases:
        a_pat, b_pat, c_pat = pat_A(p, q), pat_B(p, q), pat_C(p, q)
        u_set = set(range(1, n))
        dist_a = Counter()
        dist_b_ref = Counter()
        dist_c_rec = Counter()
        inv_a = Counter()
        inv_c_comp = Counter()
        for pi in itertools.permutations(range(1, n + 1)):
            d = des(pi)
            s = ides(pi)
            # Check Lemma 1 complement laws: Des(pi^c) = U \ Des(pi)
            if p == 2 and q == 3 and n == 5:
                assert set(des(comp_perm(pi))) == (u_set - set(d))
                assert set(ides(comp_perm(pi))) == {n - x for x in (u_set - set(s))}
            is_inv = (inv_perm(pi) == pi)
            if avoids(pi, a_pat):
                dist_a[(d, s)] += 1
                if is_inv:
                    inv_a[d] += 1
            if avoids(pi, b_pat):
                s_ref = tuple(sorted(n - x for x in s))
                dist_b_ref[(d, s_ref)] += 1
            if avoids(pi, c_pat):
                d_c = tuple(sorted(u_set - set(d)))
                s_c = tuple(sorted(u_set - set(s)))
                dist_c_rec[(d_c, s_c)] += 1
                if is_inv:
                    inv_c_comp[d_c] += 1

        check(f"thm_1_1_joint_dist_n{n}_p{p}_q{q}", dist_a == dist_b_ref and len(dist_a) > 0)
        check(f"dahlberg_perm_reciprocity_n{n}_p{p}_q{q}", dist_a == dist_c_rec)
        check(f"thm_1_2_involution_refinement_n{n}_p{p}_q{q}", inv_a == inv_c_comp and len(inv_a) > 0)

    # Also verify Theorem 1.2 for p = 0 endpoint on n = 6: A_{0,3} = 321, C_{0,3} = 123
    a03, c03 = pat_A(0, 3), pat_C(0, 3)
    inv_03_a, inv_03_c = Counter(), Counter()
    u6 = set(range(1, 6))
    for pi in itertools.permutations(range(1, 7)):
        if inv_perm(pi) == pi:
            d = des(pi)
            if avoids(pi, a03):
                inv_03_a[d] += 1
            if avoids(pi, c03):
                inv_03_c[tuple(sorted(u6 - set(d)))] += 1
    check("thm_1_2_p0_endpoint_n6", inv_03_a == inv_03_c and a03 == (3, 2, 1) and c03 == (1, 2, 3))

    cert = {
        "arxiv": "2612.10924",
        "title": "Descent-set refinements of two major-index conjectures",
        "checks_passed": len(checks),
        "total_checks": len(checks),
        "n6_p2_q3_avoiders": sum(dist_a.values()),
        "n6_p2_q3_involutions": sum(inv_a.values()),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")


if __name__ == "__main__":
    main()
