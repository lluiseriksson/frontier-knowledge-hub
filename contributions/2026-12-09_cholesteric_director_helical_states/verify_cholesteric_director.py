#!/usr/bin/env python3
"""Exact verifier for Chirality-Tuned Tricriticality in Helical Quantum Directors (arXiv:2612.09984)."""
from fractions import Fraction
import hashlib
import json


def vec_dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_nematic_q_tensor_identity():
    # Eq (eq:q): q_i = n_i n_i^T - (1/3) I_3 has Tr(q_i) = 0 and
    # (n_i . n_j)^2 = Tr(q_i q_j) + 1/3 for arbitrary unit rational directors n_i, n_j!
    directors = [
        [Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)],
        [Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)],
        [Fraction(-4, 9), Fraction(7, 9), Fraction(4, 9)],
    ]
    def make_q(n):
        return [
            [n[r] * n[c] - (Fraction(1, 3) if r == c else Fraction(0)) for c in range(3)]
            for r in range(3)
        ]

    qs = [make_q(n) for n in directors]
    for n, q in zip(directors, qs):
        assert vec_dot(n, n) == 1
        assert q[0][0] + q[1][1] + q[2][2] == 0
    checked = 0
    for n1, q1 in zip(directors, qs):
        for n2, q2 in zip(directors, qs):
            lhs = vec_dot(n1, n2) ** 2
            q1_dot_q2 = sum(q1[r][c] * q2[r][c] for r in range(3) for c in range(3))
            assert lhs == q1_dot_q2 + Fraction(1, 3)
            checked += 1
    return checked


def check_zb_parameterization_and_helical_bonds():
    # Eq (eq:zb)-(eq:bondc):
    # <q> = diag((-z+b)/2, (-z-b)/2, z) where z = <n_z^2 - 1/3>, b = <n_x^2 - n_y^2>.
    # Rotating by rational Chebyshev (cos(2a), sin(2a)):
    # <q_i>:<q_{i+mu}> = (3/2) z^2 + (1/2) b^2 cos(2a) and <C_{i,mu}> = (1/2) b^2 v_mu sin(2a).
    nx2 = Fraction(5, 12)
    ny2 = Fraction(3, 12)
    nz2 = 1 - nx2 - ny2
    assert nx2 + ny2 + nz2 == 1
    z = nz2 - Fraction(1, 3)
    b = nx2 - ny2
    q0 = [(-z + b) / 2, (-z - b) / 2, z]
    assert sum(q0) == 0
    assert q0 == [nx2 - Fraction(1, 3), ny2 - Fraction(1, 3), nz2 - Fraction(1, 3)]

    samples = []
    for t_half in [Fraction(1, 2), Fraction(1, 3)]:
        c1 = (1 - t_half ** 2) / (1 + t_half ** 2)
        s1 = (2 * t_half) / (1 + t_half ** 2)
        assert c1 ** 2 + s1 ** 2 == 1
        c2 = c1 ** 2 - s1 ** 2
        s2 = 2 * c1 * s1
        assert c2 ** 2 + s2 ** 2 == 1
        qrot_xx = (-z + b * c2) / 2
        qrot_yy = (-z - b * c2) / 2
        qrot_zz = z
        bond_q = q0[0] * qrot_xx + q0[1] * qrot_yy + q0[2] * qrot_zz
        expected_q = Fraction(3, 2) * (z ** 2) + Fraction(1, 2) * (b ** 2) * c2
        assert bond_q == expected_q
        bond_c_v1 = Fraction(1, 2) * (b ** 2) * s2
        assert (bond_q - Fraction(3, 2) * (z ** 2)) ** 2 + bond_c_v1 ** 2 == (Fraction(1, 2) * (b ** 2)) ** 2
        samples.append(str(bond_q))
    return samples


def check_tricritical_energy_balance():
    # Eq (eq:energygeneral): pure nematic z-phase at z = 2/3, b = 0: -1 - (9/2)*(4/9) = -3.
    z_nem = Fraction(2, 3)
    e_nem = -1 - Fraction(9, 2) * (z_nem ** 2)
    assert e_nem == -3
    return str(e_nem)


def main():
    r1 = check_nematic_q_tensor_identity()
    r2 = check_zb_parameterization_and_helical_bonds()
    r3 = check_tricritical_energy_balance()
    cert = {
        "paper": "2612.09984",
        "title": "Chirality-tuned tricriticality in helical product states of quantum directors",
        "checks": 3,
        "q_pairs": r1,
        "helical_bonds": r2,
        "e_nem": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 QPAIRS={r1} BONDS={r2} ENEM={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
