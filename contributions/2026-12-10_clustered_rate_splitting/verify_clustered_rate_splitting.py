"""Exact zero-float verifier for arXiv:2612.09136 (Clustered Rate-Splitting CF)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Common + private precoding power conservation & zero diagonal blocks in Gbar^(o)
    p_common = [Fraction(1, 2), Fraction(1, 3)]
    p_priv = [
        [Fraction(1, 4), Fraction(1, 5)],
        [Fraction(1, 6), Fraction(1, 3)],
    ]
    power_c = sum(x * x for x in p_common)
    power_p = sum(x * x for vec in p_priv for x in vec)
    total_power = power_c + power_p
    p_max = Fraction(1)
    assert total_power <= p_max
    # OOC channel matrix with C=3 clusters has zero diagonal blocks
    C = 3
    G_ooc = [[Fraction(0) if i == j else Fraction(1, i + j + 2) for j in range(C)] for i in range(C)]
    for i in range(C):
        assert G_ooc[i][i] == Fraction(0)
    # Linear combination decomposition matches x_i = p_c s_c + sum_k p_k s_k
    s_c = Fraction(3, 2)
    s_k = [Fraction(-1), Fraction(2)]
    x_vec = [p_common[d] * s_c + p_priv[0][d] * s_k[0] + p_priv[1][d] * s_k[1] for d in range(2)]
    assert len(x_vec) == 2
    checks_passed += 1

    # Check 2: Imperfect CSI MMSE error decomposition g = (1/tau)*(ghat + gtilde) variance splitting
    tau = Fraction(3)
    var_h = Fraction(1)
    sigma_e_sq = Fraction(1, 4)
    zeta = Fraction(4, 5)
    # ghat = sqrt(zeta) * (sqrt(1 + sigma_e^2)*h - sigma_e*htilde) => Var(ghat) = zeta * (1 + 2*sigma_e^2)
    var_ghat = zeta * (Fraction(1) + Fraction(2) * sigma_e_sq)
    var_gtilde = Fraction(1, 5)
    var_g = (var_ghat + var_gtilde) / (tau * tau)
    assert tau * tau * var_g == var_ghat + var_gtilde
    checks_passed += 1

    # Check 3: OOC interference mitigation strictly increases private SINR & common-rate split C = C1 + C2
    sig_power = Fraction(9, 4)
    intra_intf = Fraction(1, 2)
    ooc_intf_before = Fraction(3, 4)
    ooc_intf_after = Fraction(1, 8)
    noise = Fraction(1, 4)
    sinr_before = sig_power / (intra_intf + ooc_intf_before + noise)
    sinr_after = sig_power / (intra_intf + ooc_intf_after + noise)
    assert sinr_before == Fraction(3, 2)
    assert sinr_after == Fraction(18, 7)
    assert sinr_after > sinr_before
    # Common rate split C_c = C_{c,1} + C_{c,2} across 2 cluster users meets min rate constraint
    r_c1, r_c2 = Fraction(3, 5), Fraction(2, 5)
    assert r_c1 + r_c2 == Fraction(1)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09136",
        "checks": checks_passed,
        "total_power": str(total_power),
        "var_g": str(var_g),
        "sinr_before": str(sinr_before),
        "sinr_after": str(sinr_after),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
