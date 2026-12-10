#!/usr/bin/env python3
"""Exact verifier for Short-Range Multipolar London Dispersion (arXiv:2612.09914)."""
from fractions import Fraction
import hashlib
import json


def check_dipole_interaction_tensor_traceless():
    # Eq (eq:interfragment-vee): Cartesian dipole-dipole tensor T_{ab} = (delta_{ab} R^2 - 3 R_a R_b) / R^5
    # Verify exact trace = 0 across non-axis-aligned rational vectors R = (Rx, Ry, Rz) with integer R^2:
    vecs = [
        (Fraction(1), Fraction(2), Fraction(2)),    # R^2 = 9, R = 3
        (Fraction(2), Fraction(3), Fraction(6)),    # R^2 = 49, R = 7
        (Fraction(1), Fraction(4), Fraction(8)),    # R^2 = 81, R = 9
    ]
    t_xx_vals = []
    for rx, ry, rz in vecs:
        r2 = rx * rx + ry * ry + rz * rz
        T = [
            [(r2 if a == b else Fraction(0)) - 3 * ([rx, ry, rz][a] * [rx, ry, rz][b]) for b in range(3)]
            for a in range(3)
        ]
        assert T[0][0] + T[1][1] + T[2][2] == 0
        # Verify symmetry T^T == T:
        assert all(T[a][b] == T[b][a] for a in range(3) for b in range(3))
        t_xx_vals.append(str(T[0][0]))
    return t_xx_vals


def check_mp2_spin_decomposition_positivity():
    # Eq (eq:mp2-correlation):
    # E_corr^MP2 = - sum (ia|jb)[2(ia|jb) - (ib|ja)] / Delta_{ij}^{ab}.
    # Symmetrizing (i,a) <-> (j,b) pairs gives:
    #   x(2x - y) + y(2y - x) == (x - y)^2 + x^2 + y^2 >= 0 identically!
    pairs = [
        (Fraction(1, 3), Fraction(1, 5), Fraction(4, 3)),
        (Fraction(-2, 5), Fraction(1, 4), Fraction(7, 5)),
        (Fraction(3, 7), Fraction(3, 7), Fraction(2)),
    ]
    total_corr = Fraction(0)
    for x, y, delta in pairs:
        assert delta > 0
        sym_num = x * (2 * x - y) + y * (2 * y - x)
        assert sym_num == (x - y) ** 2 + x * x + y * y >= 0
        total_corr -= sym_num / delta
    assert total_corr < 0
    return str(total_corr)


def check_orbital_gap_and_fragment_neutrality():
    # Eq (eq:interfragment-vee) + Eq (mp2):
    # Orbital gap Delta = eps_a + eps_b - eps_i - eps_j > 0 when eps_a > eps_i and eps_b > eps_j;
    # Fragment neutrality q_A = n_A - e_A = 0 cancels long-range monopole term.
    occ = [Fraction(-1, 2), Fraction(-3, 5)]
    virt = [Fraction(2, 5), Fraction(3, 4)]
    min_gap = None
    for ei in occ:
        for ej in occ:
            for ea in virt:
                for eb in virt:
                    delta = ea + eb - ei - ej
                    assert delta == (ea - ei) + (eb - ej) > 0
                    min_gap = delta if min_gap is None else min(min_gap, delta)
    # Neutral 4-particle fragment-fragment Coulomb balance:
    qA = [Fraction(1), Fraction(-1)]
    qB = [Fraction(1), Fraction(-1)]
    assert sum(qA) == 0 and sum(qB) == 0
    assert sum(qa * qb for qa in qA for qb in qB) == 0
    return str(min_gap)


def main():
    r1 = check_dipole_interaction_tensor_traceless()
    r2 = check_mp2_spin_decomposition_positivity()
    r3 = check_orbital_gap_and_fragment_neutrality()
    cert = {
        "paper": "2612.09914",
        "title": "Short-range multipolar resolution of London dispersion without empirical damping",
        "checks": 3,
        "txx": r1,
        "mp2": r2,
        "min_gap": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 TXX={r1} MP2={r2} MINGAP={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
