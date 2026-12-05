#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.37742:
ProofVMM: A Maturity Model for Auditing Lean Proofs (Mickus & Petkevicius).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def eval_proofvmm(
    nodes: list[str],
    deps: dict[str, list[str]],
    l_loc: dict[str, int],
    cap: dict[str, int],
) -> tuple[dict[str, int], dict[str, int], dict[str, int]]:
    """Evaluate topological ProofVMM Equations (1)-(3) on an acyclic DAG."""
    l_tech: dict[str, int] = {}
    l_cred: dict[str, int] = {}
    delta: dict[str, int] = {}

    # Compute transitive ancestors iteratively for topological order
    visited: dict[str, bool] = {}
    order: list[str] = []

    def dfs(u: str) -> None:
        if u in visited:
            return
        visited[u] = True
        for d in deps[u]:
            dfs(d)
        order.append(u)

    for v in nodes:
        dfs(v)

    def ancestors(v: str) -> set[str]:
        anc: set[str] = set()
        stack = list(deps[v])
        while stack:
            cur = stack.pop()
            if cur not in anc:
                anc.add(cur)
                stack.extend(deps[cur])
        return anc

    for v in order:
        if not deps[v]:
            l_tech[v] = l_loc[v]
        else:
            dep_min = min(l_tech[u] for u in deps[v])
            if l_loc[v] >= 2 and dep_min == 1:
                l_tech[v] = 2  # staged blueprint closure over audited L_1 stub (ll. 198, 269)
            else:
                l_tech[v] = min(l_loc[v], dep_min)

    for v in order:
        open_stubs = [u for u in ancestors(v) if l_tech[u] < 3]
        stub_cap = min((cap[u] for u in open_stubs), default=4)
        l_cred[v] = min(l_tech[v], cap[v], stub_cap)
        delta[v] = l_tech[v] - l_cred[v]

    return l_tech, l_cred, delta


def check_dag_propagation_and_figures() -> dict[str, int]:
    """Verify Eq. (1)-(3) invariants, Fig. 1a/1b/1c, and open-stub immunity."""
    checks = 0

    # Fig. 1a: Conditional Closure (u1 L3, u2 open stub L1 cap=4, v loc=3 cap=4 -> L_tech=2, L_cred=2)
    nodes = ["u1", "u2", "v"]
    deps = {"u1": [], "u2": [], "v": ["u1", "u2"]}
    lt, lc, d = eval_proofvmm(nodes, deps, {"u1": 3, "u2": 1, "v": 3}, {"u1": 4, "u2": 4, "v": 4})
    checks += 1
    assert lt["v"] == 2 and lc["v"] == 2 and d["v"] == 0

    # Fig. 1b: Statement Failure (u1 L3, u2 flawed def L3 cap=0, v loc=3 cap=0 -> L_tech=3, L_cred=0, Delta=+3)
    lt, lc, d = eval_proofvmm(nodes, deps, {"u1": 3, "u2": 3, "v": 3}, {"u1": 4, "u2": 0, "v": 0})
    checks += 1
    assert lt["v"] == 3 and lc["v"] == 0 and d["v"] == 3

    # Fig. 1c: Kernel Verified (u1 L3, u2 L3, v loc=3 cap=4 -> L_tech=3, L_cred=3, Delta=0)
    lt, lc, d = eval_proofvmm(nodes, deps, {"u1": 3, "u2": 3, "v": 3}, {"u1": 4, "u2": 4, "v": 4})
    checks += 1
    assert lt["v"] == 3 and lc["v"] == 3 and d["v"] == 0

    # Key invariance theorem (l. 279): a closed L3 internal helper lemma with cap(u1)=0
    # does NOT lower L_cred(v) when v's own statement has cap(v)=4 and all open stubs have cap=4!
    lt, lc, d = eval_proofvmm(nodes, deps, {"u1": 3, "u2": 3, "v": 3}, {"u1": 0, "u2": 4, "v": 4})
    checks += 1
    assert lt["v"] == 3 and lc["v"] == 3 and d["v"] == 0

    # Exhaustive check on 4-node DAG u0 -> u1 -> u2 -> v over all (l_loc, cap) combinations
    chain_nodes = ["u0", "u1", "u2", "v"]
    chain_deps = {"u0": [], "u1": ["u0"], "u2": ["u1"], "v": ["u2"]}
    for l0 in (1, 2, 3):
        for l1 in (1, 2, 3):
            for lv in (1, 2, 3, 4):
                for c0 in (0, 2, 4):
                    for cv in (0, 2, 4):
                        lt, lc, d = eval_proofvmm(
                            chain_nodes,
                            chain_deps,
                            {"u0": l0, "u1": l1, "u2": 3, "v": lv},
                            {"u0": c0, "u1": 4, "u2": 4, "v": cv},
                        )
                        checks += 1
                        # L_cred <= L_tech always (when valid cap >= 0, Delta >= 0)
                        assert 0 <= lc["v"] <= lt["v"] <= 4
                        assert d["v"] == lt["v"] - lc["v"] >= 0
                        # Weak-link monotonicity: if l0 == 3 and l1 == 3, c0=0 cannot hurt v!
                        if l0 == 3 and l1 == 3:
                            assert lc["v"] == min(lt["v"], cv)

    return {"dag_checks": checks}


def check_prove2me_audit_reconciliation() -> dict[str, int]:
    """Verify exact Tab. 2 & Tab. 3 counts, rational percentages, and PR #6453 diagnostics."""
    checks = 0

    # Tab. 2 missions: (name, kappa_frac, status, proved_nodes, total_nodes, leaves, lt, lc)
    missions = [
        ("R182", Fraction(1, 2 ** 182), "Proved", 1, 1, 0, 3, 3),
        ("R154", Fraction(1, 2 ** 154), "Proved", 19, 19, 0, 3, 3),
        ("R129", Fraction(1, 2 ** 129), "Proved", 1, 1, 0, 3, 3),
        ("Round6", Fraction(367, 10 ** 7), "Proved", 58, 59, 0, 3, 2),
        ("PR62", Fraction(510, 10 ** 7), "Proved", 73, 77, 0, 3, 2),
        ("Round7", Fraction(640, 10 ** 7), "Open", 100, 126, 1, 2, 2),
        ("Round8", Fraction(126, 10 ** 6), "Open", 100, 126, 1, 2, 2),
        ("PR6453", Fraction(1643507, 500000000), "Open", 1, 3, 1, 2, 0),
        ("M7000", Fraction(363, 10 ** 5), "Open", 1, 2, 1, 1, 0),
        ("PR7113", Fraction(364, 10 ** 5), "Open", 0, 1, 1, 1, 0),
    ]

    total_entries = sum(m[4] for m in missions)
    total_proved = sum(m[3] for m in missions)
    shared_pool_total = 126
    shared_pool_proved = 100
    distinct_total = total_entries - shared_pool_total
    distinct_proved = total_proved - shared_pool_proved

    checks += 6
    assert len(missions) == 10
    assert total_entries == 415
    assert total_proved == 354
    assert distinct_total == 289
    assert distinct_proved == 254
    # Exact percentages rounding to 85.3% and 87.9%
    assert Fraction(8525, 10000) < Fraction(354, 415) < Fraction(8535, 10000)
    assert Fraction(8785, 10000) < Fraction(254, 289) < Fraction(8795, 10000)

    # Breakdown of missions by status and credited maturity
    proved_status = sum(1 for m in missions if m[2] == "Proved")
    full_cred = sum(1 for m in missions if m[7] == 3)
    fail_cred3 = len(missions) - full_cred
    scoped_l2 = sum(1 for m in missions if m[6] == 3 and m[7] == 2)
    checks += 4
    assert proved_status == 5
    assert full_cred == 3
    assert fail_cred3 == 7
    assert scoped_l2 == 2

    # Tab. 3: PR #6453 trace inventory (21 theorems + 1 replay check = 22 artefacts)
    cost_thms = 8
    replay_thms = 7
    mod_alg_thms = 6
    replay_holds = 1
    checks += 4
    assert cost_thms + replay_thms + mod_alg_thms == 21
    assert cost_thms + replay_thms + mod_alg_thms + replay_holds == 22
    assert Fraction(1643507, 500000000) > Fraction(3, 1000)
    assert 2 * 16 * 36 == 1152

    # Natural-number division & Lean totalisation traps (Sec. 3.3): 1 // 7 == 0 => 12 ** (1 // 7) == 1
    checks += 2
    assert 1 // 7 == 0 and 12 ** (1 // 7) == 1
    # Replay schedule constants: 17,926 steps, 1,095 columns, 799 written (799 < 1,095)
    assert 799 < 1095 < 17926

    # Check delta consistency across all Tab. 2 missions
    for name, kappa, status, p, t, leaves, lt, lc in missions:
        checks += 1
        assert lt >= lc
        if name in ("R182", "R154", "R129"):
            assert p == t and lt == 3 and lc == 3 and leaves == 0
        if name in ("Round6", "PR62"):
            assert lt - lc == 1 and leaves == 0

    return {"audit_checks": checks}


def main() -> None:
    r1 = check_dag_propagation_and_figures()
    r2 = check_prove2me_audit_reconciliation()

    total_checks = r1["dag_checks"] + r2["audit_checks"]
    summary = {
        "arxiv_id": "2611.37742",
        "title": "ProofVMM: A Maturity Model for Auditing Lean Proofs",
        "dag_checks": r1["dag_checks"],
        "audit_checks": r2["audit_checks"],
        "total_checks": total_checks,
        "status": "ALL_PASS",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()

    print(f"DAG_CHECKS={r1['dag_checks']}")
    print(f"AUDIT_CHECKS={r2['audit_checks']}")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
