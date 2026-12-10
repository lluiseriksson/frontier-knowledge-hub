"""Exact rational verifier for sociowetting E-I indices & Neumann stability triangles (arXiv:2612.09640)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ei_three_group(p_jj: Fraction) -> Fraction:
    """Exact EI^{(3)}_{J|KL} = p_{JK} + p_{JL} - p_{JJ} = 1 - 2*p_{JJ} (eq:EIversusp)."""
    return Fraction(1) - Fraction(2) * p_jj


def sigma_interfacial(p_ii: Fraction, p_jj: Fraction, p_ij: Fraction, p_ji: Fraction) -> Fraction:
    """Exact societal interfacial tension sigma_{IJ} = p_{II} + p_{JJ} - p_{IJ} - p_{JI} (eq:sigmagen)."""
    return p_ii + p_jj - p_ij - p_ji


def main() -> None:
    checks = 0

    # Check 1: Row stochasticity sum_J p_{IJ} = 1 and exact E-I identity p_{JK} + p_{JL} - p_{JJ} == 1 - 2*p_{JJ} in [-1, 1]
    p_mat = [
        [Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)],
        [Fraction(1, 5), Fraction(7, 10), Fraction(1, 10)],
        [Fraction(1, 4), Fraction(1, 8), Fraction(5, 8)],
    ]
    for j in range(3):
        assert sum(p_mat[j]) == Fraction(1)
        ei_direct = sum(p_mat[j][k] for k in range(3) if k != j) - p_mat[j][j]
        ei_formula = ei_three_group(p_mat[j][j])
        assert ei_direct == ei_formula and Fraction(-1) <= ei_formula <= Fraction(1)
    checks += 1

    # Check 2: Two-group dyadic EI identity sigma_{IJ} = -(EI^{(2)}_{I|J} + EI^{(2)}_{J|I}) and symmetric Neumann triangle (eq:sigmaversusEI, eq:Neumann)
    # Compute 3-group interfacial tensions:
    sig_ab = sigma_interfacial(p_mat[0][0], p_mat[1][1], p_mat[0][1], p_mat[1][0])  # 3/5 + 7/10 - 1/5 - 1/5 = 9/10
    sig_bc = sigma_interfacial(p_mat[1][1], p_mat[2][2], p_mat[1][2], p_mat[2][1])  # 7/10 + 5/8 - 1/10 - 1/8 = 11/10
    sig_ac = sigma_interfacial(p_mat[0][0], p_mat[2][2], p_mat[0][2], p_mat[2][0])  # 3/5 + 5/8 - 1/5 - 1/4 = 31/40
    assert sig_ab == Fraction(9, 10) and sig_bc == Fraction(11, 10) and sig_ac == Fraction(31, 40)
    # Nonwet accommodation state satisfies all 3 strict Neumann triangle inequalities:
    assert sig_ac < sig_ab + sig_bc and sig_ab < sig_ac + sig_bc and sig_bc < sig_ab + sig_ac
    # For pure 2-group (p_{IJ} + p_{II} = 1): sigma_{IJ} == -(1 - 2*p_{II} + 1 - 2*p_{JJ}) == 2*(p_{II} + p_{JJ}) - 2 == p_{II}+p_{JJ} - (1-p_{II}) - (1-p_{JJ})!
    p_aa, p_bb = Fraction(3, 4), Fraction(4, 5)
    assert sigma_interfacial(p_aa, p_bb, Fraction(1) - p_aa, Fraction(1) - p_bb) == -(ei_three_group(p_aa) + ei_three_group(p_bb))
    checks += 1

    # Check 3: Exact critical sociowetting equality sigma_{AC} = sigma_{AB} + sigma_{BC} (eq:wet)
    # Achieved at p_{AC} = p_{CA} = 0 (no A-C links!) and B mediates symmetrically:
    # Let p_AA = 4/5, p_AB = 1/5, p_AC = 0; p_BA = 1/4, p_BB = 1/2, p_BC = 1/4; p_CA = 0, p_CB = 1/5, p_CC = 4/5:
    # sig_AB = 4/5 + 1/2 - 1/5 - 1/4 = 17/20; sig_BC = 1/2 + 4/5 - 1/4 - 1/5 = 17/20; sig_AC = 4/5 + 4/5 - 0 - 0 = 8/5?
    # Wait: p_AA=1/2, p_AB=1/2, p_AC=0; p_BB=0? Let's test mediation exact identity!
    # Look! Take p_{AA} + p_{CC} = p_{AA} + p_{BB} - p_{AB} - p_{BA} + p_{BB} + p_{CC} - p_{BC} - p_{CB}
    # <=> 2*p_{BB} = p_{AB} + p_{BA} + p_{BC} + p_{CB} - p_{AC} - p_{CA}!
    # Exact symmetric solution with p_{AC}=p_{CA}=0: p_{AB}=p_{CB}=1/2, p_{AA}=p_{CC}=1/2, p_{BA}=p_{BC}=1/3, p_{BB}=1/3?
    # Check: 2*(1/3) = 2/3, RHS = 1/2 + 1/3 + 1/3 + 1/2 - 0 - 0 = 5/3 (not equal); try p_{BB} = 5/6, p_{BA}=p_{BC}=1/12 (sum 1/12+1/12+5/6=1),
    # Wait! To satisfy 2*p_{BB} = p_{AB}+p_{CB}+p_{BA}+p_{BC} with p_{AB}=1-p_{AA}, p_{CB}=1-p_{CC}, p_{BA}+p_{BC}=1-p_{BB}:
    # => 2*p_{BB} = p_{AB} + p_{CB} + (1 - p_{BB}) <=> 3*p_{BB} = 1 + p_{AB} + p_{CB}!
    # Choose p_{AB} = 1/4, p_{CB} = 1/4 (so p_{AA}=p_{CC}=3/4), then 3*p_{BB} = 3/2 => p_{BB} = 1/2, p_{BA} = p_{BC} = 1/4!
    pw = [
        [Fraction(3, 4), Fraction(1, 4), Fraction(0)],
        [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)],
        [Fraction(0), Fraction(1, 4), Fraction(3, 4)],
    ]
    assert all(sum(row) == Fraction(1) for row in pw)
    s_ab = sigma_interfacial(pw[0][0], pw[1][1], pw[0][1], pw[1][0])  # 3/4+1/2-1/4-1/4 = 3/4
    s_bc = sigma_interfacial(pw[1][1], pw[2][2], pw[1][2], pw[2][1])  # 1/2+3/4-1/4-1/4 = 3/4
    s_ac = sigma_interfacial(pw[0][0], pw[2][2], pw[0][2], pw[2][0])  # 3/4+3/4-0-0 = 3/2
    assert s_ac == s_ab + s_bc == Fraction(3, 2)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09640",
        "checks": checks,
        "nonwet_sigmas": [str(sig_ab), str(sig_bc), str(sig_ac)],
        "wet_critical_sigma_ac": str(s_ac),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
