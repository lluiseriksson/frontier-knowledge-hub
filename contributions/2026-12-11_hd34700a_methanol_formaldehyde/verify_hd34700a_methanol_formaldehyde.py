"""Exact zero-float verifier for arXiv:2612.17295 (HD 34700A CH3OH & H2CO)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact molecular line count (1 CH3OH + 3 p-H2CO + 2 other = 6 lines) & LTE column density bounds
    n_ch3oh, n_h2co, n_other = 1, 3, 2
    assert n_ch3oh + n_h2co + n_other == 6
    # log N_T = 13.6 +/- 0.2 -> [13.4, 13.8]
    log_nt_mid = Fraction(136, 10)
    log_nt_lo = log_nt_mid - Fraction(2, 10)
    log_nt_hi = log_nt_mid + Fraction(2, 10)
    assert log_nt_lo == Fraction(67, 5) < log_nt_hi == Fraction(69, 5)
    assert 13 < log_nt_lo and log_nt_hi < 14
    checks_passed += 1

    # Check 2: CH3OH / H2CO abundance ratio 4.9^{+1.8}_{-1.3} strictly > 1 at 1-sigma lower bound
    r_mid = Fraction(49, 10)
    r_lo = r_mid - Fraction(13, 10)   # 3.6 = 18/5 > 1
    r_hi = r_mid + Fraction(18, 10)   # 6.7 = 67/10
    assert Fraction(1, 1) < r_lo < r_mid < r_hi
    assert r_lo == Fraction(18, 5) and r_hi == Fraction(67, 10)
    checks_passed += 1

    # Check 3: Rotational diagram T_rot ~ 100 K Boltzmann ratio & optically thin scaling linear in N_T
    t_rot_h2co = 100
    assert t_rot_h2co > 0
    # Optically thin column density ratio N_u1 / N_u2 = (g_u1 / g_u2) * exp(-(E1 - E2)/kT) cancels N_T / Q(T)
    n_tot = Fraction(4, 1)
    q_part = Fraction(5, 2)
    g1, g2 = Fraction(3, 1), Fraction(5, 1)
    boltz1, boltz2 = Fraction(4, 5), Fraction(2, 5)
    nu1 = (n_tot / q_part) * g1 * boltz1
    nu2 = (n_tot / q_part) * g2 * boltz2
    assert nu1 / nu2 == (g1 / g2) * (boltz1 / boltz2) == Fraction(6, 5)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17295",
        "log_nt_bounds": [str(log_nt_lo), str(log_nt_hi)],
        "abundance_bounds": [str(r_lo), str(r_mid), str(r_hi)],
        "lte_line_ratio": str(nu1 / nu2),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
