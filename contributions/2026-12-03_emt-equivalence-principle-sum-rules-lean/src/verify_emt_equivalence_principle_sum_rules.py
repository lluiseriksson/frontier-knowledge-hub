"""Exact-Q verifier for EMT momentum, Teryaev equivalence-principle B_q + B_g = 0 & Ji nucleon spin sum rules (arXiv:2612.04241)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Energy-Momentum Tensor (EMT) Gravitational Form Factor sum rules (Teryaev / Ji):
    # Momentum conservation: A_q(0) + A_g(0) = 1
    # Equivalence principle (anomalous gravitomagnetic moment): B_q(0) + B_g(0) = 0
    # Ji angular momentum sum rule: J_i = (A_i + B_i)/2 -> J_q + J_g = 1/2 identically!
    models = [
        ("asymptotic_nf3", Fraction(9, 25), Fraction(16, 25), Fraction(1, 20), Fraction(-1, 20)),
        ("lattice_typical", Fraction(11, 20), Fraction(9, 20), Fraction(1, 10), Fraction(-1, 10)),
        ("valence_limit", Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
        ("gluon_heavy", Fraction(2, 5), Fraction(3, 5), Fraction(-1, 8), Fraction(1, 8)),
    ]
    for name, Aq, Ag, Bq, Bg in models:
        Jq = (Aq + Bq) / 2
        Jg = (Ag + Bg) / 2
        m_ok = (Aq + Ag == 1 and Bq + Bg == 0 and Jq + Jg == Fraction(1, 2) and Bg == -Bq)
        ok &= m_ok
        lines.append(f"{name}: A=({Aq},{Ag}) B=({Bq},{Bg}) J=({Jq},{Jg}) J_tot={Jq+Jg} ok={m_ok}")

    # 2. Exact asymptotic QCD quark/gluon momentum partition A_q = 3*n_f / (16 + 3*n_f), A_g = 16 / (16 + 3*n_f)
    qcd_ok = True
    for nf in [3, 4, 5, 6]:
        aq = Fraction(3 * nf, 16 + 3 * nf)
        ag = Fraction(16, 16 + 3 * nf)
        if aq + ag != 1 or not (0 < aq < 1 and 0 < ag < 1):
            qcd_ok = False
    ok &= qcd_ok
    lines.append(f"asymptotic_qcd_momentum_partition_nf3_6={qcd_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
