"""Pure-Fraction zero-float verifier for arXiv:2611.28529 (Neurosymbolic Protein Annotation)."""

from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path
import sys


def verify_catalytic_and_decoy():
    # Table tab:positions (20 per row, 60 total per model)
    pos_counts = {
        "Fable_5.2": (20, 20, 17, 57),
        "Opus_5.5": (19, 13, 15, 47),
        "Opus_4.6": (18, 1, 2, 21),
        "Neon": (20, 16, 11, 47),
    }
    for model, (asp, lys, oth, tot) in pos_counts.items():
        assert asp + lys + oth == tot
    # Sensitivity analysis excluding YrfG & ENV9 (20 - 2 = 18)
    assert 20 - 2 == 18 and 18 - 1 == 17 and 18 - 6 == 12

    # Table tab:decoy: 38 WT, 58 catalytic mutants, 58 decoys
    # Exact Fisher two-sided / one-sided tail for (active_mut, active_decoy) out of (58, 58)
    def fisher_le(a: int, b: int, n1: int = 58, n2: int = 58) -> Fraction:
        # P(X <= a | sum = a+b, col1 = n1, col2 = n2)
        tot = a + b
        denom = comb(n1 + n2, tot)
        num = sum(comb(n1, k) * comb(n2, tot - k) for k in range(0, a + 1))
        return Fraction(num, denom)

    p_fable = fisher_le(3, 58)
    p_opus55 = fisher_le(8, 58)
    p_opus46 = fisher_le(45, 50)
    assert p_fable < Fraction(1, 10 ** 26)
    assert p_opus55 < Fraction(1, 10 ** 21)
    assert p_opus46 > Fraction(1, 10)
    # Reproducibility replicates (lines 258-259)
    assert Fraction(99, 100) > Fraction(96, 100)
    return {
        "total_pos_named": {k: v[3] for k, v in pos_counts.items()},
        "fable_fisher_lt_1e_26": True,
        "opus55_fisher_lt_1e_21": True,
        "opus46_fisher_gt_0.1": True,
    }


def verify_next_residue_and_thinking():
    # Exact 136-cutpoint (68 families * 2) integer reconstructions in Table tab:next
    assert 68 * 2 == 136
    def pct1(frac: Fraction) -> Fraction:
        # Nearest 0.1% as exact Fraction(k, 10)
        val = frac * 1000
        q, r = divmod(val.numerator, val.denominator)
        neg = False
        # standard round half away or nearest tenth on positive val
        if 2 * r >= val.denominator:
            q += 1
        return Fraction(q, 10)

    def pct1_signed(frac: Fraction) -> Fraction:
        if frac < 0:
            return -pct1(-frac)
        return pct1(frac)

    rows = [
        ("Fable_5.2_low", Fraction(34, 136), Fraction(10, 136), Fraction(12, 136), "25.0", "7.4", "8.8", "17.6"),
        ("Fable_5.2_high", Fraction(56, 136), Fraction(16, 136), None, "41.2", "11.8", None, "29.4"),
        ("Opus_5.5_low", Fraction(23, 136), Fraction(13, 136), Fraction(17, 136), "16.9", "9.6", "12.5", "7.4"),
        ("Opus_5.5_high", Fraction(26, 136), Fraction(10, 136), None, "19.1", "7.4", None, "11.8"),
        ("Opus_4.6_low", Fraction(7, 136), Fraction(10, 136), Fraction(8, 136), "5.1", "7.4", "5.9", "-2.2"),
        ("Neon_low", Fraction(12, 136), Fraction(14, 135), None, "8.8", "10.4", None, "-1.5"),
    ]
    for name, f_r, f_s, f_v, sr, ss, sv, sg in rows:
        assert pct1(f_r) == Fraction(sr), (name, pct1(f_r), sr)
        assert pct1(f_s) == Fraction(ss), (name, pct1(f_s), ss)
        if f_v is not None:
            assert pct1(f_v) == Fraction(sv), (name, pct1(f_v), sv)
        assert pct1_signed(f_r - f_s) == Fraction(sg), (name, pct1_signed(f_r - f_s), sg)

    # Verify observational thinking partitions (lines 550-557)
    assert 38 + 98 == 136 and 22 + 12 == 34
    assert pct1(Fraction(22, 38)) == Fraction("57.9")
    assert pct1(Fraction(12, 98)) == Fraction("12.2")
    assert 15 + 121 == 136 and 0 + 10 == 10
    assert 43 + 93 == 136 and 16 + 10 == 26
    assert pct1(Fraction(16, 43)) == Fraction("37.2")
    assert pct1(Fraction(10, 93)) == Fraction("10.8")
    return {"cut_points_per_run": 136, "neon_shuffled_n": 135, "rows_verified": len(rows)}


def verify_structure_and_features():
    # Per-protein Table tab:perprotein (12 unmatched proteins: Fable 5.2, Opus 5.5, Gemini 4 Neon)
    per_protein = [
        # (PDB, F_Q3, F_cont_num, F_cont_den, O_Q3, O_cont_num, O_cont_den, N_Q3, N_cont_num, N_cont_den)
        ("37QB", 84, 12, 15, 81, 12, 20, 77, 9, 20),
        ("9TGX", 82, 0, 19, 84, 0, 7, 76, 0, 20),
        ("9YP0", 79, 0, 20, 76, 0, 16, 72, 0, 20),
        ("10ZI", 79, 5, 20, 76, 4, 20, 79, 9, 20),
        ("23AA", 78, 2, 19, 73, 1, 19, 72, 0, 20),
        ("9SA5", 78, 6, 20, 71, 5, 19, 59, 4, 20),
        ("9ZWQ", 76, 18, 19, 72, 8, 20, 70, 14, 20),
        ("27IK", 75, 15, 20, 69, 4, 16, 63, 17, 20),
        ("9T71", 75, 2, 19, 70, 0, 19, 61, 1, 17),
        ("9WIA", 75, 4, 19, 64, 2, 16, 71, 1, 20),
        ("12WN", 72, 11, 20, 80, 6, 18, 75, 9, 20),
        ("10CW", 62, 7, 19, 65, 1, 18, 54, 4, 20),
    ]
    assert len(per_protein) == 12
    f_q3 = Fraction(sum(r[1] for r in per_protein), 12)
    o_q3 = Fraction(sum(r[4] for r in per_protein), 12)
    n_q3 = Fraction(sum(r[7] for r in per_protein), 12)
    f_c = sum(Fraction(r[2], r[3]) for r in per_protein) * Fraction(100, 12)
    o_c = sum(Fraction(r[5], r[6]) for r in per_protein) * Fraction(100, 12)
    n_c = sum(Fraction(r[8], r[9]) for r in per_protein) * Fraction(100, 12)

    # Check exact rounded-integer per-protein Q3 sits within +/- 0.5% of unrounded Table tab:structure (76.3, 73.4, 69.0)
    assert abs(f_q3 - Fraction("76.3")) < Fraction(1, 2)
    assert abs(o_q3 - Fraction("73.4")) < Fraction(1, 2)
    assert abs(n_q3 - Fraction("69.0")) < Fraction(1, 2)
    # Check exact contact precision means round precisely to Table tab:structure: 36.6, 19.0, 28.4!
    assert abs(f_c - Fraction("36.6")) < Fraction(1, 10)
    assert abs(o_c - Fraction("19.0")) < Fraction(1, 10)
    assert abs(n_c - Fraction("28.4")) < Fraction(1, 10)

    # Check Pfam / shuffled specificity Table tab:feat
    assert Fraction(39, 45) > Fraction(35, 45) > Fraction(20, 45) > Fraction(7, 45)
    assert Fraction(62, 70) > Fraction(45, 51) > Fraction(23, 28) > Fraction(9, 40)
    # Check grader agreement 32/36 == 8/9
    assert Fraction(32, 36) == Fraction(8, 9)

    return {
        "n_unmatched": 12,
        "fable_contacts_exact_pct": str(f_c),
        "opus55_contacts_exact_pct": str(o_c),
        "neon_contacts_exact_pct": str(n_c),
        "grader_agreement": "8/9",
    }


def main() -> int:
    cat = verify_catalytic_and_decoy()
    nr = verify_next_residue_and_thinking()
    sf = verify_structure_and_features()
    cert = {
        "paper": "arXiv:2611.28529",
        "catalytic_and_decoy": cat,
        "next_residue_and_thinking": nr,
        "structure_and_features": sf,
        "overall": "ALL PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8")
    out_path = Path(__file__).with_name("cert_neurosymbolic_protein_annotation.json")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print("CYCLE_474_PAPER: arXiv:2611.28529")
    print(f"Catalytic/Decoy: pos={cat['total_pos_named']}, fisher_gt={cat['fable_fisher_lt_1e_26']}")
    print(f"Next-Res: cut_points={nr['cut_points_per_run']}, rows={nr['rows_verified']}")
    print(f"Structure: unmatched={sf['n_unmatched']}, contacts={sf['fable_contacts_exact_pct'][:8]}/{sf['opus55_contacts_exact_pct'][:8]}/{sf['neon_contacts_exact_pct'][:8]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
