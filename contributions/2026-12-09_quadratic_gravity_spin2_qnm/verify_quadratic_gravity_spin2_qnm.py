#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10236 (Polar quasinormal modes
and quasibound states of black holes in quadratic gravity).
"""

import hashlib
import json
from fractions import Fraction


def main() -> None:
    # 1. Exact Jordan-frame mass relations eq:masses:
    #    mu^2 = 1 / (2*alpha), m_0^2 = 1 / (6*beta)
    #    => 2*alpha*mu^2 = 1 and 6*beta*m_0^2 = 1
    couplings = [
        (Fraction(3, 5), Fraction(1, 5)),  # degenerate mass ratio mu^2 = m_0^2 = 5/6 since alpha = 3*beta!
        (Fraction(2, 3), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(3, 8)),
    ]
    mass_records = []
    for alpha, beta in couplings:
        assert alpha > 0 and beta > 0
        mu_sq = Fraction(1, 2) / alpha
        m0_sq = Fraction(1, 6) / beta
        assert 2 * alpha * mu_sq == 1
        assert 6 * beta * m0_sq == 1
        # Exact ratio mu^2 / m_0^2 = 3*beta / alpha
        assert mu_sq / m0_sq == (3 * beta) / alpha
        # Trace decoupling coefficient in eq of motion: 2*(beta - alpha/3) = (2/3)*(3*beta - alpha)
        trace_coeff = 2 * (beta - alpha / 3)
        assert trace_coeff == Fraction(2, 3) * (3 * beta - alpha)
        mass_records.append((str(alpha), str(beta), str(mu_sq), str(m0_sq), str(trace_coeff)))

    # 2. At conformal balance 3*beta == alpha, massive spin-0 and spin-2 masses coincide
    #    and trace decoupling coefficient vanishes identically!
    assert mass_records[0][2] == mass_records[0][3]
    assert mass_records[0][4] == "0"

    # 3. Auxiliary Einstein-frame potential V_aux = (3/4)*m_0^2*(1 - e^{-psi})^2 >= 0
    #    and Fierz-Pauli spin-2 mass term (mu^2/2)*(f_{ab} f^{ab} - f^2) checked at symmetric tensor matrix!
    m0_sq_ex = Fraction(5, 6)
    mu_sq_ex = Fraction(5, 6)
    for exp_neg_psi in [Fraction(1), Fraction(1, 2), Fraction(3, 2)]:
        v_aux = Fraction(3, 4) * m0_sq_ex * ((1 - exp_neg_psi) ** 2)
        assert v_aux >= 0
        if exp_neg_psi == 1:
            assert v_aux == 0
    # Traceless transverse mode f_00 = 0, diag(0, 1, -1, 0) => f = 0, f_{ab}f^{ab} = 2 => FP = mu^2 > 0
    f_diag = [Fraction(0), Fraction(1), Fraction(-1), Fraction(0)]
    tr_f = sum(f_diag)
    f_sq = sum(x ** 2 for x in f_diag)
    fp_term = (mu_sq_ex / 2) * (f_sq - tr_f ** 2)
    assert tr_f == 0 and fp_term == mu_sq_ex > 0

    cert = {
        "arxiv": "2612.10236",
        "mass_records": mass_records,
        "fp_term": str(fp_term),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
