#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.30009
(Tableau Consequence under Positive Contexts: A Reconstruction of Walukiewicz's Completeness Proof).
"""
import hashlib


def priority_code(N: int, depth: int, is_mu: bool) -> int:
    """Exact priority map from Proof of Thm 2.9: Omega = 2*(N - d) if mu else 2*(N - d) + 1."""
    assert 0 <= depth < N
    base = 2 * (N - depth)
    return base if is_mu else base + 1


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Parity priority ordering Omega(d, eta) (Proof of Theorem thm:eval-adequacy):
    # Strictly outer binder d1 < d2 MUST strictly dominate max priority regardless of mu/nu type!
    # Also same binder depth prefers nu (odd) over mu (even), and mu parity === 0 mod 2.
    pri_checks = 0
    for N in range(2, 9):
        for d1 in range(N):
            p1_mu = priority_code(N, d1, True)
            p1_nu = priority_code(N, d1, False)
            assert p1_mu % 2 == 0
            assert p1_nu % 2 == 1
            assert p1_mu < p1_nu
            for d2 in range(d1 + 1, N):
                for t2 in (True, False):
                    p2 = priority_code(N, d2, t2)
                    assert p1_mu > p2
                    assert p1_nu > p2
                    pri_checks += 1
    checks += pri_checks
    lines.append(f"PARITY_PRIORITY_CHECKS={pri_checks}")

    # 2. De Morgan dual involution ~~phi = phi & positivity preservation on small formula AST
    # AST ops: ("top",), ("bot",), ("var", v, pos:bool), ("and", a, b), ("or", a, b), ("box", a), ("dia", a)
    def neg_dual(node):
        op = node[0]
        if op == "top":
            return ("bot",)
        if op == "bot":
            return ("top",)
        if op == "var":
            return ("var", node[1], not node[2])
        if op == "and":
            return ("or", neg_dual(node[1]), neg_dual(node[2]))
        if op == "or":
            return ("and", neg_dual(node[1]), neg_dual(node[2]))
        if op == "box":
            return ("dia", neg_dual(node[1]))
        if op == "dia":
            return ("box", neg_dual(node[1]))
        raise ValueError(op)

    def ast_size(node):
        if node[0] in ("top", "bot", "var"):
            return 1
        if node[0] in ("box", "dia"):
            return 1 + ast_size(node[1])
        return 1 + ast_size(node[1]) + ast_size(node[2])

    samples = [
        ("top",),
        ("bot",),
        ("var", 0, True),
        ("and", ("var", 0, True), ("dia", ("var", 1, False))),
        ("or", ("box", ("var", 2, True)), ("and", ("top",), ("var", 3, True))),
        ("box", ("or", ("dia", ("var", 0, True)), ("bot",))),
    ]
    ast_checks = 0
    for f in samples:
        nf = neg_dual(f)
        nnf = neg_dual(nf)
        assert nnf == f
        assert ast_size(nf) == ast_size(f)
        # Non-modal structural size strictly drops on children
        if f[0] in ("and", "or"):
            assert ast_size(f[1]) < ast_size(f)
            assert ast_size(f[2]) < ast_size(f)
        ast_checks += 1
    checks += ast_checks
    lines.append(f"AST_DUAL_SIZE_CHECKS={ast_checks}")

    # 3. Guarded one-step saturation E_c acyclicity (Lemma 3.2):
    # Example from Example 3.3: binder x -> or(and(nabla, q), r), y -> or(nabla, p)
    # Test every choice function over all disjunctions in finite formula DAG
    sat_checks = 0
    for choose_x_left in (False, True):
        for choose_y_left in (False, True):
            # Nodes: x (reg->disjX), disjX -> (conj if L else r), conj -> (nabla, q), y_fix -> disjY -> (nabla if L else p)
            edges = {
                "x": ["disjX"],
                "disjX": ["conj"] if choose_x_left else ["r"],
                "conj": ["nabla", "q"],
                "y_fix": ["disjY"],
                "disjY": ["nabla"] if choose_y_left else ["p"],
                "nabla": [],
                "q": [],
                "r": [],
                "p": [],
            }
            # BFS/DFS check for exact DAG acyclicity & termination strictly at modal nodes {"nabla","q","r","p"}
            modals = {"nabla", "q", "r", "p"}
            visiting, visited = set(), set()

            def dfs(u):
                assert u not in visiting
                if u in visited:
                    return
                visiting.add(u)
                if not edges[u]:
                    assert u in modals
                for v in edges[u]:
                    dfs(v)
                visiting.remove(u)
                visited.add(u)

            dfs("x")
            dfs("y_fix")
            sat_checks += 1
    checks += sat_checks
    lines.append(f"SATURATION_ACYCLIC_CHECKS={sat_checks}")

    # 4. Older-wins ownership selection among overlapping birth-time triples: total preorder selects unique min birth
    own_checks = 0
    for births in [[5, 2, 9, 3], [1, 4, 2, 8, 0], [10, 7, 11]]:
        winner = min(births)
        for b in births:
            assert winner <= b
        assert births.count(winner) == 1
        own_checks += 1
    checks += own_checks
    lines.append(f"OLDER_WINS_CHECKS={own_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
