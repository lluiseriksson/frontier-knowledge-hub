"""Exact zero-float verifier for arXiv:2612.08781 (Modal Logic Deep & Shallow HOL Embeddings)."""
from __future__ import annotations

import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Kripke axiom K ([](p -> q) -> ([]p -> []q)) holds on ALL 16 binary relations over 2 worlds (lem:schemasound)
    # Worlds W = {0, 1}; enumerate all 16 relations R on WxW and all 16 valuations (p, q) in {F,T}^4!
    all_relations = [
        {(w, v) for bit, (w, v) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]) if (mask >> bit) & 1}
        for mask in range(16)
    ]

    def box(r: set[tuple[int, int]], prop: tuple[bool, bool], w: int) -> bool:
        return all(prop[v] for v in (0, 1) if (w, v) in r)

    for r in all_relations:
        for p_mask in range(4):
            p = (bool(p_mask & 1), bool(p_mask & 2))
            for q_mask in range(4):
                q = (bool(q_mask & 1), bool(q_mask & 2))
                imp = (not p[0] or q[0], not p[1] or q[1])
                for w in (0, 1):
                    lhs = box(r, imp, w)
                    rhs = (not box(r, p, w)) or box(r, q, w)
                    assert (not lhs) or rhs
    checks_passed += 1

    # Check 2: Frame correspondence on 2-world frames: T ([]p -> p) <-> reflexive; 4 ([]p -> [][]p) <-> transitive (thm:faithful)
    t_valid_count = 0
    for r in all_relations:
        is_refl = (0, 0) in r and (1, 1) in r
        holds_t = True
        for p_mask in range(4):
            p = (bool(p_mask & 1), bool(p_mask & 2))
            for w in (0, 1):
                if box(r, p, w) and not p[w]:
                    holds_t = False
        assert holds_t == is_refl
        if holds_t:
            t_valid_count += 1
    assert t_valid_count == 4

    s4_valid_count = 0
    for r in all_relations:
        is_trans = all(((u, v) not in r or (v, w) not in r or (u, w) in r) for u in (0, 1) for v in (0, 1) for w in (0, 1))
        holds_4 = True
        for p_mask in range(4):
            p = (bool(p_mask & 1), bool(p_mask & 2))
            box_p = (box(r, p, 0), box(r, p, 1))
            for w in (0, 1):
                if box_p[w] and not box(r, box_p, w):
                    holds_4 = False
        assert holds_4 == is_trans
        if holds_4:
            s4_valid_count += 1
    checks_passed += 1

    # Check 3: S5 equivalence relation count (= Bell_2 = 2) and KD45 relation count on W = {0, 1} (lem:schemasound)
    s5_rels = []
    kd45_rels = []
    for r in all_relations:
        is_refl = (0, 0) in r and (1, 1) in r
        is_sym = all(((u, v) not in r or (v, u) in r) for u in (0, 1) for v in (0, 1))
        is_trans = all(((u, v) not in r or (v, w) not in r or (u, w) in r) for u in (0, 1) for v in (0, 1) for w in (0, 1))
        is_serial = all(any((w, v) in r for v in (0, 1)) for w in (0, 1))
        is_eucl = all(((u, v) not in r or (u, w) not in r or (v, w) in r) for u in (0, 1) for v in (0, 1) for w in (0, 1))
        if is_refl and is_sym and is_trans:
            s5_rels.append(r)
        if is_serial and is_trans and is_eucl:
            kd45_rels.append(r)
    assert len(s5_rels) == 2
    assert len(kd45_rels) == 4
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08781",
        "checks": checks_passed,
        "t_valid": t_valid_count,
        "s4_valid": s4_valid_count,
        "s5_kd45_counts": [len(s5_rels), len(kd45_rels)],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
