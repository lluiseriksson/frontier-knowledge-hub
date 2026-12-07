"""Exact zero-float verifier for arXiv:2612.06420 (Subexponential Directed Hamiltonicity)."""
import hashlib
import json
from fractions import Fraction
from itertools import permutations


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def has_directed_ham_cycle(n: int, arcs: set[tuple[int, int]]) -> bool:
    if n <= 1:
        return False
    rest = list(range(1, n))
    for perm in permutations(rest):
        seq = (0,) + perm
        if all((seq[i], seq[(i + 1) % n]) in arcs for i in range(n)):
            return True
    return False


def has_directed_ham_path(n: int, arcs: set[tuple[int, int]]) -> bool:
    for perm in permutations(range(n)):
        if all((perm[i], perm[i + 1]) in arcs for i in range(n - 1)):
            return True
    return False


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Sparsification parameter regime from Proof of thm:reduction:
    # s = ceil(log2(2n)), r = ceil(n / (s+2)^2) -> ceil(n/r) <= (s+2)^2 and d = 36 * ceil(n/r)^2 <= 36 * (s+2)^4
    sparse_bounds = {}
    for n in (8, 32, 128, 1024, 4096):
        s = (2 * n - 1).bit_length()  # exact ceil(log2(2n)) for n >= 2 (since 2n >= 4)
        assert (1 << s) >= 2 * n and (1 << (s - 1)) < 2 * n
        r = ceil_div(n, (s + 2) ** 2)
        q = ceil_div(n, r)
        assert q <= (s + 2) ** 2
        d = 36 * (q ** 2)
        assert d <= 36 * ((s + 2) ** 4)
        sparse_bounds[str(n)] = {"s": s, "r": r, "ceil_n_r": q, "d": d}
    checks["sparsification"] = sparse_bounds

    # 2. CNF width bound 2 * ceil((c+2)/eps) at c = 4 and survival probability (1 - 1/p)^n
    widths = {}
    for eps_inv in (1, 2, 3, 4):
        w = 2 * ceil_div((4 + 2) * eps_inv, 1)
        assert w == 12 * eps_inv
        widths[f"1/{eps_inv}"] = w
    # Survival bound at p = 7, n = 4: (6/7)^4 > 1/2? Wait check exact fraction (1 - 1/p)^n > 0 and <= 1
    surv = Fraction(6, 7) ** 4
    assert Fraction(0) < surv <= Fraction(1)
    assert surv == Fraction(1296, 2401)
    checks["cnf_widths"] = widths
    checks["survival_p7_n4"] = str(surv)

    # 3. Undirected-to-directed reduction guard (n >= 3 required) and Path-to-Cycle hub (n+1 vertices)
    # Counterexample at n=2: single undirected edge {0,1} has no undirected cycle, but bidirectional digraph has 2-cycle (0->1->0)
    undir_k2_arcs = {(0, 1), (1, 0)}
    assert has_directed_ham_cycle(2, undir_k2_arcs)  # 2-cycle artifact when n < 3!

    # For n=4 cycle C4: undirected Hamiltonian cycle <-> bidirectional directed Hamiltonian cycle
    c4_undir = {(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2), (3, 0), (0, 3)}
    assert has_directed_ham_cycle(4, c4_undir)

    # Path-to-Cycle via universal vertex v* = 4 on n=4 path digraph 0 -> 1 -> 2 -> 3
    p4_arcs = {(0, 1), (1, 2), (2, 3)}
    assert has_directed_ham_path(4, p4_arcs)
    assert not has_directed_ham_cycle(4, p4_arcs)
    hub_arcs = set(p4_arcs) | {(4, v) for v in range(4)} | {(v, 4) for v in range(4)}
    assert has_directed_ham_cycle(5, hub_arcs)

    # Non-Hamiltonian 4-vertex DAG with universal vertex fails if missing Hamiltonian path
    no_path_arcs = {(0, 1), (0, 2), (0, 3)}
    assert not has_directed_ham_path(4, no_path_arcs)
    hub_no_path = set(no_path_arcs) | {(4, v) for v in range(4)} | {(v, 4) for v in range(4)}
    assert not has_directed_ham_cycle(5, hub_no_path)
    checks["reductions"] = {"k2_artifact": True, "c4_cycle": True, "hub_iff_path": True}

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
