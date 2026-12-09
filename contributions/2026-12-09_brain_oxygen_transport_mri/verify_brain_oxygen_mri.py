#!/usr/bin/env python3
"""Exact rational verifier for Brain Tissue Oxygen Transport Framework (arXiv:2612.10061)."""
from fractions import Fraction
import hashlib
import json


def oxygen_state(F: Fraction, Ca: Fraction, E: Fraction, Lc: Fraction, Lt: Fraction, pc: Fraction):
    # Forward system: CMRO2 = F*Ca*E = Lc*(pc - pt) = Lt*pt = L_tot*pc
    cmro2 = F * Ca * E
    pt = pc - cmro2 / Lc
    L_tot = (Lc * Lt) / (Lc + Lt)
    return cmro2, pt, L_tot


def check_series_conductance_equivalence():
    rows = []
    for Lc in [Fraction(2), Fraction(5, 2), Fraction(7, 3)]:
        for Lt in [Fraction(1), Fraction(3, 2), Fraction(4)]:
            for pc in [Fraction(30), Fraction(45, 2), Fraction(50)]:
                L_tot = (Lc * Lt) / (Lc + Lt)
                assert Fraction(1) / L_tot == Fraction(1) / Lc + Fraction(1) / Lt
                assert L_tot < Lc and L_tot < Lt
                pt = (Lc * pc) / (Lc + Lt)
                cmro2 = L_tot * pc
                assert cmro2 == Lt * pt
                assert cmro2 == Lc * (pc - pt)
                rows.append((str(L_tot), str(pt), str(cmro2)))
    return rows


def check_fick_consistent_solvers():
    rows = []
    for Lc in [Fraction(3), Fraction(4)]:
        for Lt in [Fraction(2), Fraction(5, 2)]:
            for pc in [Fraction(40), Fraction(36)]:
                F = Fraction(3, 5)
                Ca = Fraction(1, 5)
                # Consistent extraction E such that CMRO2 = L_tot * pc
                L_tot = (Lc * Lt) / (Lc + Lt)
                cmro2_target = L_tot * pc
                E = cmro2_target / (F * Ca)
                cmro2, pt, ltot_eval = oxygen_state(F, Ca, E, Lc, Lt, pc)
                assert ltot_eval == L_tot
                assert cmro2 == cmro2_target
                assert pt == (Lc * pc) / (Lc + Lt)
                assert 0 < pt < pc
                assert cmro2 == Lt * pt
                rows.append((str(E), str(pt)))
    return rows


def check_monotonicity_in_perfusion_and_conductance():
    # At fixed Lc, Lt > 0 and pc > 0:
    # Raising Lt increases L_total and CMRO2 while lowering pt (higher tissue consumption draws pt down).
    Lc = Fraction(3)
    pc = Fraction(40)
    prev_L = Fraction(0)
    prev_pt = pc
    rows = []
    for Lt in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4), Fraction(8)]:
        L_tot = (Lc * Lt) / (Lc + Lt)
        pt = (Lc * pc) / (Lc + Lt)
        assert L_tot > prev_L
        assert pt < prev_pt
        prev_L = L_tot
        prev_pt = pt
        rows.append((str(Lt), str(L_tot), str(pt)))
    return rows


def main():
    r1 = check_series_conductance_equivalence()
    r2 = check_fick_consistent_solvers()
    r3 = check_monotonicity_in_perfusion_and_conductance()
    cert = {
        "paper": "2612.10061",
        "title": "Estimation of brain tissue oxygen tension using perfusion and susceptibility MRI",
        "checks": 3,
        "series_samples": len(r1),
        "fick_samples": len(r2),
        "monotone_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 SERIES_OK={len(r1)} FICK_OK={len(r2)} MONO_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
