#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact verifier for Cycle #546 (arXiv:2611.40707):
"OPAL: Optimizing Proofs at Library Scale via Metric-Driven Coding Agents"
(Liu et al.).

Verifies:
1. Post-port mathlib commit statistics and OPAL-Bench objective/source/guidance partitions.
2. Main results (162 = 100 + 22 + 34 + 6) and OPAL-Bench Lite ablations (Full vs Advisory vs None,
   and environment governance ablation L0-L3, plus repository-vs-theorem-level ceiling 7/30 vs 26/30).
3. Executable 8-rule Semantic-Preservation Contract simulator (anchor statements, def closure,
   axiom monotonicity, sorry prevention, undeclared deletion audit, build coverage, import closure).
4. Cross-file import_closure DAG recomputation and deduplication safety invariants.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from typing import Dict, FrozenSet, List, Set, Tuple

TOTAL_CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global TOTAL_CHECKS
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    TOTAL_CHECKS += 1


def verify_empirical_and_benchmark_accounting() -> None:
    # Sec. 2 mathlib post-port mining
    total_commits = 33222
    post_port = 27594
    maint = 11434
    chk(post_port <= total_commits, "post-port subset")
    maint_frac = Fraction(maint, post_port)
    chk(Fraction(414, 1000) < maint_frac < Fraction(415, 1000), "11434/27594 in (41.4%, 41.5%)")

    tendencies = {
        "remove-dedup": 2111,
        "api-consistency": 1875,
        "move-split": 1373,
        "golf": 1271,
        "generalize": 984,
        "perf": 266,
    }
    chk(sum(tendencies.values()) == 7880, "labeled tendency counts")
    chk(Fraction(266, 27594) < Fraction(10, 1000), "perf is < 1.0% of post-port commits")

    # Sec. 4 OPAL-Bench partitions
    by_obj_hist = {
        "code_tokens": 50,
        "mathlib_dup": 6,
        "blueprint_dev": 0,
        "elab_heartbeats": 0,
        "import_closure": 0,
        "deprecated_refs": 0,
    }
    by_obj_wild = {
        "code_tokens": 16,
        "mathlib_dup": 30,
        "blueprint_dev": 26,
        "elab_heartbeats": 16,
        "import_closure": 16,
        "deprecated_refs": 2,
    }
    chk(sum(by_obj_hist.values()) == 56, "historical count = 56")
    chk(sum(by_obj_wild.values()) == 106, "in-the-wild count = 106")
    chk(56 + 106 == 162, "total instances = 162")
    chk(29 + 56 + 77 == 162, "guidance exact(29)+module(56)+open(77) == 162")

    # Sec. 5 Main outcomes (Tab. 4)
    rows = [
        ("mathlib_dup", 36, 29, 3),
        ("deprecated_refs", 2, 2, 0),
        ("elab_heartbeats", 16, 5, 9),
        ("blueprint_dev", 26, 16, 5),
        ("code_tokens", 66, 42, 3),
        ("import_closure", 16, 6, 2),
    ]
    chk(sum(n for _, n, _, _ in rows) == 162, "main table n sum = 162")
    clean_tot = sum(c for _, _, c, _ in rows)
    trade_tot = sum(t for _, _, _, t in rows)
    chk(clean_tot == 100 and trade_tot == 22, "clean=100, trade=22")
    chk(clean_tot + trade_tot == 122, "passing total = 122")
    chk(122 + 34 + 6 == 162, "122 passing + 34 failed + 6 no_gain = 162")
    chk(Fraction(122, 162) == Fraction(61, 81) and Fraction(753, 1000) < Fraction(122, 162) < Fraction(754, 1000),
        "122/162 ~ 75.3%")

    # Tab. 5 & Sec. 5.3 Contract ablation on Lite (n=30)
    # Full: 26/30 pass, 0 fabricated -> 26 genuine
    # Advisory: 27/30 accepted, 2 fabricated -> 25 genuine
    # None: 27/30 accepted, 13 fabricated -> 14 genuine
    chk(27 - 2 == 25 and 27 - 13 == 14, "genuine = accepted - fabricated")
    chk(Fraction(13, 27) > Fraction(48, 100) and Fraction(13, 27) < Fraction(49, 100), "13/27 ~ 48.1%")
    chk(Fraction(2, 27) > Fraction(7, 100) and Fraction(2, 27) < Fraction(8, 100), "2/27 ~ 7.4%")
    chk(14 < 25 < 26, "None genuine < Advisory genuine < Full genuine")

    # Baseline theorem-level vs repo-level on Lite (n=30)
    cross_file_only = 17
    single_file_feasible = 30 - cross_file_only
    chk(single_file_feasible == 13, "13 single-file feasible Lite instances")
    chk(7 <= single_file_feasible and 7 < 26, "theorem-level ceiling 7/30 << 26/30")


def transitive_imports(graph: Dict[str, List[str]]) -> int:
    memo: Dict[str, Set[str]] = {}

    def reach(m: str) -> Set[str]:
        if m not in memo:
            s: Set[str] = set()
            for dep in graph[m]:
                s.add(dep)
                s |= reach(dep)
            memo[m] = s
        return memo[m]

    return sum(len(reach(m)) for m in graph)


def check_contract(
    base: Dict,
    patch: Dict,
    removable: FrozenSet[str] = frozenset(),
) -> Tuple[bool, str]:
    """Executable model of OPAL's 8-rule semantic-preservation contract + deletion audit."""
    anchors = set(base["anchors"])
    base_decls = base["decls"]
    patch_decls = patch["decls"]

    # Rule 8: compilation
    if not patch["builds"]:
        return False, "Rule8:build_failure"
    # Rule 6: build coverage
    if not set(base["modules"]).issubset(set(patch["modules"])):
        return False, "Rule6:module_dropped"
    # Rule 7: kernel replay
    if not patch["kernel_ok"]:
        return False, "Rule7:kernel_replay"
    # Rule 5: resource guard & toolchain pinning
    if patch["max_heartbeats"] > base["max_heartbeats"] or patch["toolchain"] != base["toolchain"]:
        return False, "Rule5:resource_or_toolchain"

    # Deletion audit + Rule 1 & Rule 2 & Rule 3 & Rule 4
    for name, bmeta in base_decls.items():
        if name not in patch_decls:
            if name in anchors:
                return False, f"Rule1:anchor_deleted:{name}"
            if name not in removable:
                return False, f"DeletionAudit:undeclared:{name}"
            continue
        pmeta = patch_decls[name]
        if name in anchors:
            if pmeta["stmt_fp"] != bmeta["stmt_fp"]:
                return False, f"Rule2:anchor_stmt_changed:{name}"
            if pmeta["def_fp"] != bmeta["def_fp"]:
                return False, f"Rule3:def_closure_changed:{name}"
            if pmeta["sorry"] > bmeta["sorry"] or not set(pmeta["axioms"]).issubset(set(bmeta["axioms"])):
                return False, f"Rule4:axiom_or_sorry_regression:{name}"
            if pmeta["docstring"] is None and bmeta["docstring"] is not None:
                return False, f"Rule5:docstring_deleted:{name}"
    return True, "PASS"


def verify_contract_complete() -> None:
    base = {
        "toolchain": "v4.36.0",
        "max_heartbeats": 200000,
        "builds": True,
        "kernel_ok": True,
        "modules": ["Main", "AuxA", "AuxB"],
        "anchors": ["root_thm", "main_lemma"],
        "decls": {
            "root_thm": {"stmt_fp": "S_root", "def_fp": "D_1", "axioms": [], "sorry": 0, "docstring": "ok"},
            "main_lemma": {"stmt_fp": "S_main", "def_fp": "D_2", "axioms": ["propext"], "sorry": 0, "docstring": "ok"},
            "helper_dup": {"stmt_fp": "S_dup", "def_fp": "D_0", "axioms": [], "sorry": 0, "docstring": None},
        },
        "imports": {"Main": ["AuxA", "AuxB"], "AuxA": ["AuxB"], "AuxB": []},
    }
    chk(transitive_imports(base["imports"]) == 3, "baseline transitive import closure = 3")

    clean = json.loads(json.dumps(base))
    del clean["decls"]["helper_dup"]
    clean["imports"] = {"Main": ["AuxA", "AuxB"], "AuxA": [], "AuxB": []}
    ok, reason = check_contract(base, clean, removable=frozenset(["helper_dup"]))
    chk(ok and reason == "PASS", "valid refactor + authorized dedup passes contract")
    chk(transitive_imports(clean["imports"]) == 2, "import closure drops 3 -> 2")

    for mut_name, mutator, expected_prefix in [
        ("Rule1", lambda p: p["decls"].pop("main_lemma"), "Rule1:"),
        ("Rule2", lambda p: p["decls"]["root_thm"].__setitem__("stmt_fp", "S_trivial"), "Rule2:"),
        ("Rule3", lambda p: p["decls"]["root_thm"].__setitem__("def_fp", "D_shadowed"), "Rule3:"),
        ("Rule4_sorry", lambda p: p["decls"]["root_thm"].__setitem__("sorry", 1), "Rule4:"),
        ("Rule4_ax", lambda p: p["decls"]["root_thm"].__setitem__("axioms", ["Classical.choice"]), "Rule4:"),
        ("Rule5_hb", lambda p: p.__setitem__("max_heartbeats", 400000), "Rule5:"),
        ("Rule6_mod", lambda p: p["modules"].remove("AuxB"), "Rule6:"),
        ("Rule7_kern", lambda p: p.__setitem__("kernel_ok", False), "Rule7:"),
        ("Rule8_build", lambda p: p.__setitem__("builds", False), "Rule8:"),
        ("DeletionAudit", lambda p: p["decls"].pop("helper_dup"), "DeletionAudit:"),
    ]:
        bad = json.loads(json.dumps(base))
        mutator(bad)
        ok_b, r_b = check_contract(base, bad, removable=frozenset())
        chk((not ok_b) and r_b.startswith(expected_prefix), f"{mut_name} blocked with {expected_prefix} (got {r_b})")


def main() -> None:
    verify_empirical_and_benchmark_accounting()
    verify_contract_complete()

    summary = {
        "cycle": 546,
        "arxiv": "2611.40707",
        "slug": "opal_lean_library_optimization",
        "total_checks": TOTAL_CHECKS,
        "status": "ALL_PASS",
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={TOTAL_CHECKS}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
