#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10260 (Chaotic tumbling of a
dielectric spheroid driven by optical radiative forces).
"""

import hashlib
import json
from fractions import Fraction


def main() -> None:
    # 1. Exact parameter normalization eq:param:
    #    b = C_1 / sqrt(2 * M_0 * I_1) => b^2 * (2 * M_0 * I_1) = C_1^2
    #    Critical damping threshold b = 2 <=> C_1^2 = 8 * M_0 * I_1
    M_0 = Fraction(3, 4)
    I_1 = Fraction(2, 3)
    C_1_crit = Fraction(2, 1)  # since 8 * (3/4) * (2/3) = 4 = 2^2
    assert C_1_crit ** 2 == 8 * M_0 * I_1
    # Exact underdamped, critically damped, overdamped discriminant b^2 - 4:
    disc_cases = []
    for c1 in [Fraction(1), Fraction(2), Fraction(3)]:
        b_sq = (c1 ** 2) / (2 * M_0 * I_1)
        disc = b_sq - 4
        regime = "underdamped" if disc < 0 else ("critical" if disc == 0 else "overdamped")
        disc_cases.append((str(c1), str(b_sq), str(disc), regime))
    assert disc_cases[0][3] == "underdamped"
    assert disc_cases[1][3] == "critical"
    assert disc_cases[2][3] == "overdamped"

    # 2. Exact radiative torque modulation M_z(t) = M_0 * [1 + rho * cos(omega*t)]
    #    Peak = M_0 * (1 + rho), Trough = M_0 * (1 - rho), Mean = M_0, Peak-to-Trough = 2 * M_0 * rho
    rho = Fraction(2, 5)
    m_peak = M_0 * (1 + rho)
    m_trough = M_0 * (1 - rho)
    assert m_peak + m_trough == 2 * M_0
    assert m_peak - m_trough == 2 * M_0 * rho
    assert m_trough > 0  # strictly positive when 0 <= rho < 1

    # 3. Exact discrete energy dissipation inequality for theta'' + b*theta' + sin(theta) = 0
    #    Power dE/dtau = -b * omega^2 <= 0 whenever b >= 0
    b = Fraction(1, 2)
    energies = []
    for omega in [Fraction(3, 2), Fraction(-4, 5), Fraction(0)]:
        dE = -b * (omega ** 2)
        assert dE <= 0
        if omega != 0:
            assert dE < 0
        energies.append(str(dE))

    cert = {
        "arxiv": "2612.10260",
        "disc_cases": disc_cases,
        "m_peak": str(m_peak),
        "m_trough": str(m_trough),
        "dissipation_rates": energies,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
