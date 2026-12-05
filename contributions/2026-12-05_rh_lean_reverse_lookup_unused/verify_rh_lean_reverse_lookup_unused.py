"""Exact rational verification for arXiv:2611.37167 (RH Lean 4 reverse lookup)."""

from fractions import Fraction
import hashlib
import json

TABLE_CR = (
    # (category, matcher, C, T, M, pub_recall_milli, pub_prec_milli, pub_inv_prec_cent, pub_ratio_cent)
    ("cross", "A", 74660, 14704, 12025, 161, 818, 122, 122),
    ("cross", "B", 74660, 38572, 33711, 452, 874, 114, 114),
    ("same", "A", 13343, 13404, 12988, 973, 969, 103, 103),
    ("same", "B", 13343, 9531, 9283, 696, 974, 103, 103),
    ("all", "A", 88003, 28108, 25013, 284, 890, 112, 112),
    ("all", "B", 88003, 48103, 42994, 489, 894, 112, 112),
    ("all", "C", 88003, 51976, 46699, 531, 898, 111, 111),
)


def check_index_and_partition() -> int:
    checks = 0
    # Module & declaration partition
    n_mod_total = 47885
    n_mod_cov = 47780
    assert n_mod_total - n_mod_cov == 105 == 104 + 1
    checks += 1

    n_decl_real = 871784
    n_zero_cross = 454574
    n_same_only = 438545
    n_true_zero = 16029
    assert n_same_only + n_true_zero == n_zero_cross
    assert n_zero_cross < n_decl_real
    checks += 2

    false_zero_share = Fraction(n_same_only, n_zero_cross)
    true_zero_share = Fraction(n_true_zero, n_decl_real)
    private_share = Fraction(60349, n_same_only)
    assert Fraction(9645, 10000) < false_zero_share < Fraction(9655, 10000)
    assert Fraction(180, 10000) < true_zero_share < Fraction(185, 10000)
    assert Fraction(1375, 10000) < private_share < Fraction(1380, 10000)
    checks += 3

    # Pre-consolidation invariance check (40e56bab02)
    mapped_zero_cross = 452153
    cur_same_only = 437349
    old_same_only = 437138
    old_zero_cross = 451942
    flips = 211
    assert mapped_zero_cross - old_zero_cross == flips == cur_same_only - old_same_only
    cur_ratio = Fraction(cur_same_only, mapped_zero_cross)
    old_ratio = Fraction(old_same_only, old_zero_cross)
    assert Fraction(96725, 100000) < cur_ratio < Fraction(96735, 100000)
    assert Fraction(96720, 100000) < old_ratio < Fraction(96730, 100000)
    assert abs(cur_ratio - old_ratio) < Fraction(2, 10000)
    assert Fraction(flips, cur_same_only) < Fraction(5, 10000)
    assert Fraction(931, cur_same_only) < Fraction(22, 10000)
    checks += 6
    return checks


def check_capture_recapture() -> int:
    checks = 0
    rows_by_key = {(cat, m): (C, T, M) for cat, m, C, T, M, *_ in TABLE_CR}

    # Stratified additivity across Cross-file + Same-file
    for m_all, m_cross, m_same in (("A", "A", "A"), ("B", "B", "B"), ("C", "B", "A")):
        c_all, t_all, o_all = rows_by_key[("all", m_all)]
        c_cr, t_cr, o_cr = rows_by_key[("cross", m_cross)]
        c_sm, t_sm, o_sm = rows_by_key[("same", m_same)]
        assert c_cr + c_sm == c_all == 88003
        assert t_cr + t_sm == t_all
        assert o_cr + o_sm == o_all
        checks += 3

    # Exact identity checks on all 7 rows of Table 2
    for cat, m, C, T, M, rec_milli, prec_milli, inv_cent, rat_cent in TABLE_CR:
        recall = Fraction(M, C)
        precision = Fraction(M, T)
        lp_est = Fraction(C * T, M)
        chap_est = Fraction((C + 1) * (T + 1), M + 1) - 1
        assert lp_est / C == 1 / precision == Fraction(T, M)
        diff = lp_est - chap_est
        exact_diff = Fraction((C - M) * (T - M), M * (M + 1))
        assert diff == exact_diff > 0
        ratio_gap = (lp_est - chap_est) / C
        assert 0 < ratio_gap < Fraction(16, 1000000)  # paper states <= 1.6e-5
        assert abs(recall * 1000 - rec_milli) <= Fraction(1, 2)
        assert abs(precision * 1000 - prec_milli) <= Fraction(1, 2)
        assert abs((1 / precision) * 100 - inv_cent) <= Fraction(1, 2)
        assert abs((chap_est / C) * 100 - rat_cent) <= Fraction(1, 2)
        checks += 8

    # Uncaptured cross-file elaboration blind spot for Matcher B/C
    assert 74660 - 33711 == 40949
    # Recall heterogeneity between Same-file and Cross-file for Matcher A
    assert Fraction(12988, 13343) > 6 * Fraction(12025, 74660)
    checks += 2

    # Exhaustive identity & inequality verification on integer grid 1 <= M <= min(C, T) <= 12
    for C in range(1, 13):
        for T in range(1, 13):
            for M in range(1, min(C, T) + 1):
                lp = Fraction(C * T, M)
                chap = Fraction((C + 1) * (T + 1), M + 1) - 1
                assert lp / C == Fraction(T, M)
                assert lp - chap == Fraction((C - M) * (T - M), M * (M + 1)) >= 0
                assert chap / C <= Fraction(T, M)
                checks += 1
    return checks


def check_good_toulmin_zero_estimator() -> int:
    checks = 0
    # Paper Sec. II-A / takamatsu2026coverage:
    # For coverage q in (0, 1), s = -(1 - q)/q satisfies E[s^{K'}] = ((1-q) + q*s)^k = 0 for all k >= 1
    for denom in range(2, 11):
        for num in range(1, denom):
            q = Fraction(num, denom)
            s = -(1 - q) / q
            assert (1 - q) + q * s == 0
            for k in range(1, 7):
                # Sum_{j=0..k} C(k, j) q^j (1-q)^{k-j} s^j = 0
                from math import comb
                exp_val = sum(comb(k, j) * (q ** j) * ((1 - q) ** (k - j)) * (s ** j) for j in range(k + 1))
                assert exp_val == 0
                checks += 1
    return checks


def main() -> None:
    idx = check_index_and_partition()
    cr = check_capture_recapture()
    gt = check_good_toulmin_zero_estimator()
    total = idx + cr + gt
    payload = json.dumps({"index": idx, "capture_recapture": cr, "good_toulmin": gt, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"INDEX_CHECKS={idx}")
    print(f"CR_CHECKS={cr}")
    print(f"GOOD_TOULMIN_CHECKS={gt}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
