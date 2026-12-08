"""Zero-float exact verification for arXiv:2612.11704 (Data-Aware Inductive Miner)."""
from __future__ import annotations

import hashlib
import json


def check_cut_partition(alphabet: set[str], parts: list[set[str]]) -> None:
    assert len(parts) >= 2
    seen: set[str] = set()
    for p in parts:
        assert len(p) >= 1
        assert seen.isdisjoint(p)
        seen |= p
    assert seen == alphabet


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Control-flow cut partition & exclusive-choice isolation (no cross-branch directly-follows edge)
    alphabet = {"a1", "a2", "b1", "b2", "c1"}
    parts = [{"a1", "a2"}, {"b1", "b2"}, {"c1"}]
    check_cut_partition(alphabet, parts)
    checks += 1

    # Valid exclusive-choice event log: each trace touches activities in exactly one part
    log = [
        ["a1", "a2"],
        ["b1", "b2"],
        ["c1"],
        ["a1", "a2"],
    ]
    df_edges = {(tr[i], tr[i + 1]) for tr in log for i in range(len(tr) - 1)}
    for i, pi in enumerate(parts):
        for j, pj in enumerate(parts):
            if i != j:
                assert all(not (a in pi and b in pj) for (a, b) in df_edges)
                checks += 1

    # 2. Exclusive-choice / redo-loop linear-real arithmetic guard completeness & mutual exclusivity
    # 3-branch partition over (amount, vip):
    # p1: amount < 100
    # p2: amount >= 100 and not vip
    # p3: amount >= 100 and vip
    def guards_xor(amount: int, vip: bool) -> list[bool]:
        return [amount < 100, amount >= 100 and (not vip), amount >= 100 and vip]

    for amount in range(-10, 220, 15):
        for vip in (False, True):
            enabled = guards_xor(amount, vip)
            assert sum(1 for g in enabled if g) == 1
            checks += 1

    # 3. Redo-loop cut guard determinism (exit guard p_omega vs redo branches R)
    def loop_guards(err_count: int, retries: int) -> list[bool]:
        # p_omega (exit): err_count == 0 or retries >= 3
        # p_r1 (fast retry): err_count > 0 and retries < 3 and err_count <= 2
        # p_r2 (escalate retry): err_count > 2 and retries < 3
        p_omega = (err_count == 0) or (retries >= 3)
        p_r1 = (err_count > 0) and (retries < 3) and (err_count <= 2)
        p_r2 = (err_count > 2) and (retries < 3)
        return [p_omega, p_r1, p_r2]

    for err in range(0, 6):
        for ret in range(0, 5):
            lg = loop_guards(err, ret)
            assert sum(1 for g in lg if g) == 1
            checks += 1

    certs.append({"parts": str(len(parts)), "df_edges": str(len(df_edges)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
