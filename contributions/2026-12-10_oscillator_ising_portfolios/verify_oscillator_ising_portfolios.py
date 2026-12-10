"""Exact rational verifier for frustrated Ising disagreement & cluster-flip energy (arXiv:2612.09632)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ising_energy(j_edges: dict[tuple[int, int], Fraction], spins: list[int]) -> Fraction:
    """Exact Ising Hamiltonian E(s) = -sum_{i<j} J_{ij} s_i s_j (eq:ising_energy)."""
    return -sum(j_val * spins[i] * spins[j] for (i, j), j_val in j_edges.items())


def disagreement_count(j_edges: dict[tuple[int, int], Fraction], spins: list[int]) -> Fraction:
    """Exact weighted disagreement D(s) = sum_{i<j} |J_{ij}| (1 - sgn(J_{ij}) s_i s_j) / 2 (eq:disagreement)."""
    tot = Fraction(0)
    for (i, j), j_val in j_edges.items():
        sgn = Fraction(1) if j_val > 0 else (Fraction(-1) if j_val < 0 else Fraction(0))
        tot += abs(j_val) * (Fraction(1) - sgn * spins[i] * spins[j]) / Fraction(2)
    return tot


def main() -> None:
    checks = 0

    # Check 1: Exact weighted Ising-disagreement duality E(s) == 2*D(s) - sum_{i<j} |J_{ij}| (eq:ising_energy)
    j_edges = {
        (0, 1): Fraction(3, 2),
        (0, 2): Fraction(-2),
        (1, 2): Fraction(5, 4),
        (1, 3): Fraction(-3, 4),
        (2, 3): Fraction(1),
    }
    sum_abs_j = sum(abs(v) for v in j_edges.values())
    assert sum_abs_j == Fraction(13, 2)
    for mask in range(1 << 4):
        s = [1 if ((mask >> k) & 1) else -1 for k in range(4)]
        e_val = ising_energy(j_edges, s)
        d_val = disagreement_count(j_edges, s)
        assert e_val == Fraction(2) * d_val - sum_abs_j
    checks += 1

    # Check 2: Exact cluster-flip energy difference Delta E_C == 2 * sum_{i in C, j not in C} J_{ij} s_i s_j (eq:cluster_energy_change)
    s0 = [1, -1, 1, 1]
    cluster = {0, 2}
    s_flip = [(-s0[k] if k in cluster else s0[k]) for k in range(4)]
    delta_direct = ising_energy(j_edges, s_flip) - ising_energy(j_edges, s0)
    boundary_sum = Fraction(0)
    for (i, j), j_val in j_edges.items():
        if (i in cluster) != (j in cluster):
            boundary_sum += j_val * s0[i] * s0[j]
    assert delta_direct == Fraction(2) * boundary_sum
    # Verify reference overlap q_ref in [0, 1] & equal energy after global spin flip Z_2 symmetry!
    assert ising_energy(j_edges, [-x for x in s0]) == ising_energy(j_edges, s0)
    q_ref = Fraction(abs(sum(s0[k] * s_flip[k] for k in range(4))), 4)
    assert q_ref == Fraction(0)
    checks += 1

    # Check 3: Portfolio protected-bond penalty identity D_{J'}(s) == D_J(s) + sum_{(i,j) in B} J_{ij} s_i s_j (eq:revised_disagreement)
    # Wait note eq:revised_disagreement removes sgn? Check exact change when J'_{ij} = -J_{ij} on protected bonds B:
    # Each term changes from |J|(1 - sgn(J) s_i s_j)/2 to |J|(1 + sgn(J) s_i s_j)/2 => diff = |J| * sgn(J) * s_i s_j = J_{ij} s_i s_j!
    b_edges = [(0, 1), (2, 3)]
    j_rev = dict(j_edges)
    for e in b_edges:
        j_rev[e] = -j_rev[e]
    diff_d = disagreement_count(j_rev, s0) - disagreement_count(j_edges, s0)
    expected_diff = sum(j_edges[e] * s0[e[0]] * s0[e[1]] for e in b_edges)
    assert diff_d == expected_diff == Fraction(-1, 2)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09632",
        "checks": checks,
        "sum_abs_j": str(sum_abs_j),
        "delta_cluster": str(delta_direct),
        "diff_d": str(diff_d),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
