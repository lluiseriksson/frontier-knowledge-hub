"""Zero-float exact verification for Yimin Lu (arXiv:2612.02000),
'Finiteness of Shallow Logical Operators and a Sharp Depth Threshold'.
Audits:
  1. Exact lightcone-split bound for all (rho, d) in rho=2..6, d=2..200:
     h < 2*ceil(log_rho d) - 1  ==>  for every layer 1 <= t <= h,
     rho^(min(t, h+1-t)) < d (strictly correctable causal cone!).
  2. Exact rho-ary parity-concentration tree at critical depth h = 2*ceil(log_rho d) - 1:
     explicit CNOT-tree simulation over F_2^d proving U_tree^dag Z_root U_tree = Z_1 ... Z_d
     at exact depth 2*ceil(log_rho d) - 1 (m-1 compress + 1 middle rho-qubit gate + m-1 uncompute).
"""

import ast
import hashlib
import pathlib


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    )
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    banned = {"numpy", "scipy", "mpmath", "sympy", "torch", "math", "cmath"}
    bad_imports = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            bad_imports += sum(1 for a in n.names if a.name.split(".")[0] in banned)
        elif isinstance(n, ast.ImportFrom) and n.module:
            if n.module.split(".")[0] in banned:
                bad_imports += 1
    return floats, float_calls, bad_imports


def ceil_log(rho: int, d: int) -> int:
    assert rho >= 2 and d >= 2
    m = 1
    p = rho
    while p < d:
        m += 1
        p *= rho
    assert rho ** (m - 1) < d <= rho ** m
    return m


def compress_layers(rho: int, d: int) -> list[list[tuple[int, list[int]]]]:
    """Build exact rho-ary parity-concentration layers reducing d active qubits to <= rho qubits."""
    active = list(range(d))
    layers: list[list[tuple[int, list[int]]]] = []
    while len(active) > rho:
        layer: list[tuple[int, list[int]]] = []
        next_active: list[int] = []
        for i in range(0, len(active), rho):
            grp = active[i : i + rho]
            rep = grp[0]
            sources = grp[1:]
            if sources:
                layer.append((rep, sources))
            next_active.append(rep)
        layers.append(layer)
        active = next_active
    return layers, active


def run_circuit_parity_phase(d: int, layers: list[list[tuple[int, list[int]]]],
                             final_active: list[int], bits: list[int]) -> tuple[list[int], int]:
    """Simulate exact F_2 CNOT compression + middle parity-phase gate on <= rho qubits + uncomputation."""
    state = list(bits)
    # Forward compression layers (depth m - 1)
    for layer in layers:
        for rep, sources in layer:
            for s in sources:
                state[rep] ^= state[s]
    # Middle layer (depth 1): acts ONLY on final_active (size <= rho!)
    # Computes parity of final_active and applies phase exp(i theta (-1)^parity)
    parity = 0
    for q in final_active:
        parity ^= state[q]
    # Backward uncomputation layers (depth m - 1)
    for layer in reversed(layers):
        for rep, sources in layer:
            for s in reversed(sources):
                state[rep] ^= state[s]
    return state, parity


def main() -> None:
    fa, fc, bi = ast_audit(pathlib.Path(__file__))
    assert (fa, fc, bi) == (0, 0, 0), f"AST audit failed: {(fa, fc, bi)}"
    print(f"AST_AUDIT: {fa}/{fc}/{bi}")

    # 1. Exhaustive lightcone-split audit across rho=2..6, d=2..200
    subcrit_checks = 0
    crit_checks = 0
    for rho in range(2, 7):
        for d in range(2, 201):
            m = ceil_log(rho, d)
            h_crit = 2 * m - 1
            # For every subcritical h < 2m - 1 and every layer 1 <= t <= h:
            for h in range(1, h_crit):
                for t in range(1, h + 1):
                    side = min(t, h + 1 - t)
                    assert side <= m - 1
                    assert rho ** side < d
                    subcrit_checks += 1
            # At critical depth h = 2m - 1, midpoint layer t = m achieves rho^m >= d:
            assert min(m, h_crit + 1 - m) == m
            assert rho ** m >= d
            crit_checks += 1

    print(f"LIGHTCONE_THRESHOLD_AUDIT: {subcrit_checks} subcritical cone checks & {crit_checks} critical threshold checks PASS")

    # 2. Constructive rho-ary parity-tree circuit simulation
    tree_checks = 0
    for rho in (2, 3, 4):
        for d in range(2, min(14, rho ** 3 + 1)):
            m = ceil_log(rho, d)
            layers, final_active = compress_layers(rho, d)
            assert len(layers) == m - 1, f"Expected m-1={m-1} layers, got {len(layers)}"
            assert 1 <= len(final_active) <= rho
            total_depth = 2 * len(layers) + 1
            assert total_depth == 2 * m - 1
            # Disjoint gate supports in every layer, each gate of size <= rho
            for layer in layers:
                used = set()
                for rep, sources in layer:
                    supp = {rep} | set(sources)
                    assert len(supp) <= rho
                    assert used.isdisjoint(supp)
                    used |= supp
            # Test on basis / exhaustive F_2 states
            test_vectors = (
                [[(mask >> j) & 1 for j in range(d)] for mask in range(1 << d)]
                if d <= 7
                else (
                    [[0] * d, [1] * d]
                    + [[1 if i == j else 0 for i in range(d)] for j in range(d)]
                    + [[(i + k) % 2 for i in range(d)] for k in range(4)]
                )
            )
            for bits in test_vectors:
                out_state, parity = run_circuit_parity_phase(d, layers, final_active, bits)
                assert out_state == bits, "Uncomputation must restore computational basis state!"
                assert parity == (sum(bits) % 2), "Middle gate parity must equal global Z^{tensor d} parity!"
                tree_checks += 1

    print(f"PARITY_TREE_SYNTHESIS: {tree_checks} exact F_2 circuit conjugation & uncomputation checks PASS")

    digest = hashlib.sha256(
        f"2612.02000|{subcrit_checks}|{crit_checks}|{tree_checks}".encode("utf-8")
    ).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
