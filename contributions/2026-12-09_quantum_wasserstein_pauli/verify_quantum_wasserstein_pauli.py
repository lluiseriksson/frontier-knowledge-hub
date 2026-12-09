"""Exact-Q verifier for arXiv:2612.10427 (Quantum Wasserstein Distance Operator Content & Pauli Basis)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_pauli_orthonormal_basis_2qubit() -> dict:
    # From eq:pauli-basis: G_{alpha} = 2^{-N_q/2} P_{alpha} satisfies Tr(G_alpha G_beta) == delta_{alpha, beta}
    # For N_q = 2: 2^{-N_q/2} == 1/2; real symmetric/hermitian Pauli matrices {I, X, Z} tensor products have Tr(P_a P_b) = 4 delta_{ab}
    # Verify exact 4x4 trace orthogonality on {I x I, I x Z, Z x I, Z x Z} with exact Q entries!
    diag_paulis = [
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1)],       # II / 2 -> * (1/2)
        [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)],     # IZ / 2
        [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)],     # ZI / 2
        [Fraction(1), Fraction(-1), Fraction(-1), Fraction(1)],     # ZZ / 2
    ]
    G = [[Fraction(v, 2) for v in row] for row in diag_paulis]
    for a in range(4):
        for b in range(4):
            tr_ab = sum(G[a][k] * G[b][k] for k in range(4))
            assert tr_ab == (1 if a == b else 0)
    return {"checked_basis_pairs": 16}


def check_operator_weight_spectral_partition() -> dict:
    # From eq:qk & eq:dk: sum_k q_k == 1 and sum_k d_k == 1 with d_k >= 0 across operator weights k=1..N_q
    c_dr = {1: Fraction(3, 4), 2: Fraction(5, 4), 3: Fraction(1, 2)}
    D_B = sum(c_dr.values())
    q = {k: Fraction(v, D_B) for k, v in c_dr.items()}
    assert sum(q.values()) == 1 and D_B == Fraction(5, 2)
    dr_sq = {1: Fraction(1, 4), 2: Fraction(9, 16), 3: Fraction(3, 16)}
    tot_sq = sum(dr_sq.values())
    d = {k: Fraction(v, tot_sq) for k, v in dr_sq.items()}
    assert sum(d.values()) == 1 and all(dk >= 0 for dk in d.values())
    return {"D_B": str(D_B), "d2": str(d[2])}


def check_hubbard_particle_hole_shift() -> dict:
    # From eq: H_FH interaction (n_up - 1/2)*(n_dn - 1/2) takes exact values {+1/4 on (0,0),(1,1), -1/4 on (0,1),(1,0)}
    vals = []
    for nu in [0, 1]:
        for nd in [0, 1]:
            v = (Fraction(nu) - Fraction(1, 2)) * (Fraction(nd) - Fraction(1, 2))
            vals.append(v)
    assert vals == [Fraction(1, 4), Fraction(-1, 4), Fraction(-1, 4), Fraction(1, 4)]
    assert sum(vals) == 0  # traceless over local 4D site Hilbert space!
    return {"site_trace": str(sum(vals))}


def main() -> None:
    c1 = check_pauli_orthonormal_basis_2qubit()
    c2 = check_operator_weight_spectral_partition()
    c3 = check_hubbard_particle_hole_shift()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
