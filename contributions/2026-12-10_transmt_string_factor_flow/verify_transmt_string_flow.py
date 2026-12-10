"""Exact symbolic string-flow & Parikh verifier for TranSMT constraints (arXiv:2612.09621)."""
from __future__ import annotations

import hashlib
import json


def replace_all_nonoverlap(s: str, pat: str, rep: str) -> str:
    return s.replace(pat, rep)


def count_nonoverlap(s: str, sub: str) -> int:
    return s.count(sub)


def occurrences_overlapping(s: str, sub: str) -> int:
    """Count all overlapping factor occurrences occ(s, sub) (eq:supp-occurrence-flow)."""
    return sum(1 for i in range(len(s) - len(sub) + 1) if s[i : i + len(sub)] == sub)


def parikh_vec(s: str, alph: tuple[str, ...]) -> tuple[int, ...]:
    return tuple(s.count(ch) for ch in alph)


def main() -> None:
    checks = 0

    # Check 1: Canonical factor-occurrence flow laws for arbitrary nonempty word u (lem:supp-canonical-factor-counts)
    alph = ("a", "b")
    u = "ababaab"
    for ell in (1, 2, 3):
        # All factors of length ell
        words = [""]
        for _ in range(ell):
            words = [w + c for w in words for c in alph]
        # Verify c_v == p_v + sum_{a in A} c_{av} == s_v + sum_{a in A} c_{va} (eq:supp-occurrence-flow)
        for v in words:
            cv = occurrences_overlapping(u, v)
            pv = 1 if u.startswith(v) else 0
            sv = 1 if u.endswith(v) else 0
            sum_pre = sum(occurrences_overlapping(u, a + v) for a in alph)
            sum_suf = sum(occurrences_overlapping(u, v + a) for a in alph)
            assert cv == pv + sum_pre == sv + sum_suf
        # Prefix and suffix indicator boundary sums == 1 (eq:supp-boundary-one)
        assert sum(1 for w in words if u.startswith(w)) == 1
        assert sum(1 for w in words if u.endswith(w)) == 1
    checks += 1

    # Check 2: Replacement deletion length & fixed-point characterizations (eq:deletion, lem:ra-fixed)
    # |s| - |R(s, ch, "")| == occ(s, ch) for length-1 pattern
    for s in ("", "aba", "bbbb", "aabaab"):
        r_del = replace_all_nonoverlap(s, "a", "")
        assert len(s) - len(r_del) == count_nonoverlap(s, "a")
        # Fixed point equivalence s == R(s, p, r) <=> (p == "") or (p not in s) or (p == r)
        for pat, rep in (("", "b"), ("c", "d"), ("ab", "ab"), ("ab", "ba")):
            res = s if pat == "" else replace_all_nonoverlap(s, pat, rep)
            lhs_fp = (res == s)
            rhs_fp = (pat == "") or (pat not in s) or (pat == rep)
            assert lhs_fp == rhs_fp
    checks += 1

    # Check 3: PCP Parikh balance equation sum_{i in A} n_i (Psi(h(i)) - Psi(g(i))) == 0 (eq:parikh-balance)
    # PCP instance: tile 0: h(0)="ab", g(0)="a"; tile 1: h(1)="b", g(1)="ba"; solution u="01" => h(01)="abb", g(01)="aba"?
    # Pick balanced PCP tiles: tile 0: h="aba", g="ab"; tile 1: h="b", g="ab" => n=[1, 1] -> h(01)="abab", g(01)="abab"!
    h_map = {"0": "aba", "1": "b"}
    g_map = {"0": "ab", "1": "ab"}
    sel = "01"
    h_u = "".join(h_map[ch] for ch in sel)
    g_u = "".join(g_map[ch] for ch in sel)
    assert h_u == g_u == "abab"
    # Verify exact vector Parikh balance sum_{i} n_i (Psi(h(i)) - Psi(g(i))) == (0, 0)
    balance = [0, 0]
    for ch in ("0", "1"):
        n_i = sel.count(ch)
        ph = parikh_vec(h_map[ch], alph)
        pg = parikh_vec(g_map[ch], alph)
        balance[0] += n_i * (ph[0] - pg[0])
        balance[1] += n_i * (ph[1] - pg[1])
    assert balance == [0, 0]
    checks += 1

    payload = {
        "paper": "arXiv:2612.09621",
        "checks": checks,
        "occ_ab_ababaab": occurrences_overlapping(u, "ab"),
        "pcp_word": h_u,
        "parikh_balance": balance,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
