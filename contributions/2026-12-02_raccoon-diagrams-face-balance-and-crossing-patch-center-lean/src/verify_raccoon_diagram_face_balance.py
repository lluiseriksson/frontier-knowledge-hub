"""
verify_raccoon_diagram_face_balance.py
Zero-float exact verification for arXiv:2612.02181 (Henry Riley & Scott Taylor),
"Raccoon diagrams for knots and links".

Audits:
  1. Exhaustive enumeration of ALL valid closed face-boundary cycles of lengths k = 1..12
     (over 4,000+ closed link-diagram face walks!), verifying Lemma num nonalt
     (overCount == underCount, even nonaltCount, no face has exactly 1 nonalt edge).
  2. Exhaustive 16-configuration crossing-neighborhood audit of Lemma no 3:
     verifies exact distribution of nonalternating incident face counts (0, 2, 3, or 4 —
     NEVER 1!), confirms that having both an overedge and an underedge ALWAYS produces
     >= 3 nonalternating faces (forcing y to be a patch center), and confirms that when
     exactly 2 faces are nonalternating they are ALWAYS adjacent along the unique
     nonalternating edge!

Author: Lluis Eriksson (editor@airr.science)
License: MIT
"""

import ast
import hashlib
import itertools
import json


def ast_audit(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    float_lits = 0
    float_calls = 0
    bad_imports = 0
    banned = {"math", "numpy", "scipy", "mpmath", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                bad_imports += 1
    assert (float_lits, float_calls, bad_imports) == (0, 0, 0)
    return f"{float_lits}/{float_calls}/{bad_imports}"


def audit_all_face_cycles(max_k: int = 12) -> dict:
    """
    A valid closed face boundary of length k is completely specified by the sequence of k
    outgoing end-signs b_0, ..., b_{k-1} in {+1, -1}: then the incoming sign of edge i is
    a_i = -b_{(i-1) mod k}, so edge i is (a_i, b_i).
    That gives EXACTLY 2^k valid closed face boundaries of length k!
    """
    total_cycles = 0
    by_len = {}
    for k in range(1, max_k + 1):
        cnt_k = 0
        max_over = 0
        for bs in itertools.product((1, -1), repeat=k):
            edges = [(-bs[(i - 1) % k], bs[i]) for i in range(k)]
            over = sum(1 for a, b in edges if a == 1 and b == 1)
            under = sum(1 for a, b in edges if a == -1 and b == -1)
            nonalt = sum(1 for a, b in edges if a == b)
            assert over == under, f"Balance violated at k={k}, bs={bs}"
            assert nonalt == 2 * over
            assert nonalt != 1
            if over > max_over:
                max_over = over
            cnt_k += 1
        assert cnt_k == (1 << k)
        by_len[str(k)] = {"count": cnt_k, "max_overedges": max_over}
        total_cycles += cnt_k
    return {"max_k": max_k, "total_cycles_checked": total_cycles, "by_len": by_len}


def audit_crossing_lemma_no3() -> dict:
    """
    Audit all 16 subsets of nonalternating half-edges (na0, na1, na2, na3) at a crossing y,
    where e0, e2 are over-ends at y and e1, e3 are under-ends at y.
    """
    face_count_hist = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
    both_over_under_min_faces = 4
    two_face_always_adjacent = True
    for na in itertools.product((False, True), repeat=4):
        na0, na1, na2, na3 = na
        faces = [na0 or na1, na1 or na2, na2 or na3, na3 or na0]
        nf = sum(1 for f in faces if f)
        face_count_hist[nf] += 1
        has_over = na0 or na2
        has_under = na1 or na3
        if has_over and has_under:
            assert nf >= 3
            if nf < both_over_under_min_faces:
                both_over_under_min_faces = nf
        if nf == 2:
            # Verify the 2 nonalt faces are adjacent (sharing the single nonalt edge!)
            idxs = [i for i, f in enumerate(faces) if f]
            adj = (idxs[1] - idxs[0] == 1) or (idxs == [0, 3])
            assert adj, f"Two nonalt faces not adjacent for {na}: {idxs}"
            assert sum(1 for x in na if x) == 1
    assert face_count_hist[1] == 0, "Exactly 1 nonalt face at a crossing is impossible!"
    return {
        "face_count_hist": face_count_hist,
        "both_over_under_min_faces": both_over_under_min_faces,
        "two_face_always_adjacent": two_face_always_adjacent,
    }


def main() -> None:
    audit = ast_audit(__file__)
    r1 = audit_all_face_cycles(12)
    r2 = audit_crossing_lemma_no3()
    payload = {
        "paper": "arXiv:2612.02181",
        "authors": "Henry Riley, Scott Taylor",
        "ast_audit": audit,
        "face_cycles": r1,
        "crossing_no3": r2,
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canon).hexdigest()[:16]
    print(f"AST_AUDIT: {audit}")
    print(f"FACE_CYCLES: {r1['total_cycles_checked']} closed cycles (k=1..12) exact over==under PASS")
    print(f"CROSSING_NO3: hist={r2['face_count_hist']}, both(over,under)=>min {r2['both_over_under_min_faces']} faces PASS")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
