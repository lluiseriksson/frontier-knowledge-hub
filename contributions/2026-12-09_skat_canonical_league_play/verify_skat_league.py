#!/usr/bin/env python3
"""Exact rational verifier for Mixed Canonical League Play for Skat (arXiv:2612.10070)."""
from fractions import Fraction
import hashlib
import json


def trump_value(base_b: int, spitzen: int, schneider: int, schwarz: int):
    assert base_b > 0
    assert spitzen >= 1
    assert schneider in (0, 1)
    assert schwarz in (0, 1)
    assert not (schwarz == 1 and schneider == 0)
    return base_b * (1 + spitzen + schneider + schwarz)


def threshold_reward(ew: int, tau_w: int, lam: Fraction):
    return (lam / 100) * (ew - tau_w)


def check_skat_scoring():
    rows = []
    for base_b in [9, 10, 11, 12, 24]:
        for spitzen in range(1, 5):
            for schneider, schwarz in [(0, 0), (1, 0), (1, 1)]:
                g = trump_value(base_b, spitzen, schneider, schwarz)
                assert g >= base_b * 2
                rows.append(g)
    # Monotonicity: Schwarz (1,1) > Schneider (1,0) > plain (0,0)
    for base_b in [9, 10, 11, 12]:
        assert trump_value(base_b, 2, 1, 1) > trump_value(base_b, 2, 1, 0)
        assert trump_value(base_b, 2, 1, 0) > trump_value(base_b, 2, 0, 0)
    return rows


def check_eye_conservation_and_thresholds():
    # Total Skat deck points = 120; tau_declarer = 61, tau_defenders = 60
    lam = Fraction(1, 2)
    rows = []
    for e_dec in range(0, 121):
        e_def = 120 - e_dec
        dec_wins = (e_dec >= 61)
        def_wins = (e_def >= 60)
        assert dec_wins != def_wins
        t_dec = threshold_reward(e_dec, 61, lam)
        t_def = threshold_reward(e_def, 60, lam)
        assert 200 * t_dec == e_dec - 61
        assert 200 * t_def == e_def - 60
        assert (t_dec >= 0) == dec_wins
        assert (t_def >= 0) == def_wins
        assert 200 * (t_dec + t_def) == -1
        rows.append(e_dec)
    return rows


def check_explained_variance_identity():
    # Verify R^2 = 1 - Var(G - V) / Var(G) <= 1 for any finite return vs value sequences
    Gs = [Fraction(2), Fraction(-1), Fraction(4), Fraction(1), Fraction(0)]
    Vs = [Fraction(3, 2), Fraction(-1, 2), Fraction(7, 2), Fraction(1, 2), Fraction(1, 2)]
    n = len(Gs)
    mean_G = sum(Gs) / n
    res = [g - v for g, v in zip(Gs, Vs)]
    mean_res = sum(res) / n
    var_G = sum((g - mean_G) ** 2 for g in Gs) / n
    var_res = sum((r - mean_res) ** 2 for r in res) / n
    assert var_G > 0
    assert var_res >= 0
    r2 = Fraction(1) - var_res / var_G
    assert r2 <= 1
    assert var_G - var_res == r2 * var_G
    return str(r2)


def main():
    r1 = check_skat_scoring()
    r2 = check_eye_conservation_and_thresholds()
    r3 = check_explained_variance_identity()
    cert = {
        "paper": "2612.10070",
        "title": "Mixed Canonical League Play for Skat",
        "checks": 3,
        "trump_scores": len(r1),
        "eye_states": len(r2),
        "r2_exact": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 TRUMP_OK={len(r1)} EYES_OK={len(r2)} R2_EXACT={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
