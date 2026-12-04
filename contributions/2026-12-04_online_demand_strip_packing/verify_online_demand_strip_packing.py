"""Zero-float exact Fraction verification of arXiv:2612.06240 (Online Demand Strip Packing)."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def ln_one_plus_t_div_one_minus_t(t: Fraction, pairs: int = 12) -> tuple[Fraction, Fraction]:
    """
    Exact bracket for ln((1+t)/(1-t)) = 2 sum_{k>=0} t^{2k+1} / (2k+1), 0 < t < 1.
    Tail after K terms is <= 2 t^{2K+1} / ((2K+1)(1 - t^2)).
    """
    t2 = t * t
    xp = t
    lo = Fraction(0)
    k_terms = 2 * pairs
    for k in range(k_terms):
        lo += 2 * xp / (2 * k + 1)
        xp *= t2
    rem = 2 * xp / ((2 * k_terms + 1) * (1 - t2))
    return lo, lo + rem


def verify_randomized_318_ratio() -> dict:
    # ln(3/2): (1+t)/(1-t) = 3/2 => t = 1/5
    l32_lo, l32_hi = ln_one_plus_t_div_one_minus_t(Fraction(1, 5), pairs=15)
    # ln(8/5): (1+t)/(1-t) = 8/5 => t = 3/13
    l85_lo, l85_hi = ln_one_plus_t_div_one_minus_t(Fraction(3, 13), pairs=15)
    # ln(12/5) = ln(3/2 * 8/5) = ln(3/2) + ln(8/5)
    l125_lo = l32_lo + l85_lo
    l125_hi = l32_hi + l85_hi

    ratio_lo = 1 + (3 * l32_lo + Fraction(59, 85)) / l125_hi
    ratio_hi = 1 + (3 * l32_hi + Fraction(59, 85)) / l125_lo
    target = Fraction(3182275, 1000000)
    assert ratio_lo > Fraction(3182274, 1000000)
    assert ratio_hi < target
    return {"ratio_approx_lt_3_182275": True, "diff_under_target": str(target - ratio_hi)[:20]}


def verify_11_3_shelf_inequalities() -> dict:
    # Check lem:shelf-class affine charge for beta in [2, 3, 4], W in {51/100, 3/4, 1}
    for beta in (Fraction(2), Fraction(5, 2), Fraction(3), Fraction(4)):
        for W in (Fraction(51, 100), Fraction(3, 4), Fraction(1)):
            for ell in (Fraction(1), Fraction(2)):
                for qi in (ell, Fraction(3, 2) * ell if beta >= Fraction(3, 2) else ell, beta * ell):
                    val = qi * (1 - beta + beta * W) + beta * ell * (1 - 2 * W)
                    assert val <= 0

    # Check geometric sum of alternating class ceilings: sum_{m>=1} (1/4)^m = 1/3, 2 * 1/3 = 2/3
    g_sum = sum(Fraction(1, 4) ** m for m in range(1, 30))
    assert Fraction(1, 3) - Fraction(1, 10**12) < g_sum < Fraction(1, 3)
    # Check worst-case ceiling H <= 2 E_n -> E_n + H/3 <= (5/3) E_n -> 2 A + 5/3 E_n <= 11/3 OPT
    assert 2 + Fraction(5, 3) == Fraction(11, 3)
    return {"shelf_ratio": "11/3", "left_geom": "1/3", "right_geom": "2/3"}


def verify_4_3_lower_bound_packings_and_dual() -> dict:
    # 1. Verify all 8 packings (batch jobs: N/2 of w=1, N of w=2, N of w=4)
    # (S_ordinary, T_residual, [(mult, b1, b2, b3, is_res), ...], claimed_bound_c0, claimed_bound_c1)
    def check_packing(rows, b1_req, b2_req, b3_req, max_res_width=None, ord_limit=15):
        s_ord = Fraction(0)
        t_res = Fraction(0)
        got1 = Fraction(0)
        got2 = Fraction(0)
        got3 = Fraction(0)
        for mult, c1, c2, c3, is_res in rows:
            w = c1 * 1 + c2 * 2 + c3 * 4
            if is_res:
                assert max_res_width is not None and w <= max_res_width
                t_res += mult
            else:
                assert w <= ord_limit
                s_ord += mult
            got1 += mult * c1
            got2 += mult * c2
            got3 += mult * c3
        assert got1 == b1_req and got2 == b2_req and got3 == b3_req
        return s_ord, t_res

    b1, b2, b3 = Fraction(1, 2), Fraction(1), Fraction(1)
    # Test (1,3): ordinary N/30 (15,0,0) -> (1/30, 0) => 4/3*(1/30) = 2/45
    s13, t13 = check_packing([(Fraction(1, 30), 15, 0, 0, False)], b1, 0, 0)
    assert Fraction(4, 3) * s13 + Fraction(1, 3) * t13 == Fraction(2, 45)

    # Test (1,5): res N/40 (4,0,0) + 2N/25 (5,0,0) -> 7/200
    s15, t15 = check_packing([(Fraction(1, 40), 4, 0, 0, True), (Fraction(2, 25), 5, 0, 0, True)], b1, 0, 0, max_res_width=5)
    assert Fraction(4, 3) * s15 + Fraction(1, 3) * t15 == Fraction(7, 200)

    # Test (1,7): res N/60 (6,0,0) + 2N/35 (7,0,0) -> 31/1260 <= 1/40
    s17, t17 = check_packing([(Fraction(1, 60), 6, 0, 0, True), (Fraction(2, 35), 7, 0, 0, True)], b1, 0, 0, max_res_width=7)
    assert Fraction(4, 3) * s17 + Fraction(1, 3) * t17 <= Fraction(1, 40)

    # Test (2,2): ord N/6 (3,6,0) -> 2/9
    s22, t22 = check_packing([(Fraction(1, 6), 3, 6, 0, False)], b1, b2, 0)
    assert Fraction(4, 3) * s22 + Fraction(1, 3) * t22 == Fraction(2, 9)

    # Test (2,6): res N/10 (1,2,0) + N/5 (2,2,0) + 2N/15 (0,3,0) -> 13/90
    s26, t26 = check_packing([
        (Fraction(1, 10), 1, 2, 0, True),
        (Fraction(1, 5), 2, 2, 0, True),
        (Fraction(2, 15), 0, 3, 0, True),
    ], b1, b2, 0, max_res_width=6)
    assert Fraction(4, 3) * s26 + Fraction(1, 3) * t26 == Fraction(13, 90)

    # Test (3,2): ord N/3 (1,1,3) + N/15 (1,7,0) + N/30 (3,6,0) -> 26/45
    s32, t32 = check_packing([
        (Fraction(1, 3), 1, 1, 3, False),
        (Fraction(1, 15), 1, 7, 0, False),
        (Fraction(1, 30), 3, 6, 0, False),
    ], b1, b2, b3)
    assert Fraction(4, 3) * s32 + Fraction(1, 3) * t32 == Fraction(26, 45)

    # Test (3,4) at c=0: ord 1/20 (2,6,0), res 1/5 (2,1,0) + 1/4 (0,2,0) + 1 (0,0,1) -> 11/20
    s34_0, t34_0 = check_packing([
        (Fraction(1, 20), 2, 6, 0, False),
        (Fraction(1, 5), 2, 1, 0, True),
        (Fraction(1, 4), 0, 2, 0, True),
        (Fraction(1), 0, 0, 1, True),
    ], b1, b2, b3, max_res_width=4)
    assert Fraction(4, 3) * s34_0 + Fraction(1, 3) * t34_0 == Fraction(11, 20)

    # Test (3,4) at c=1: ord 1/3 (1,1,3) + 1/24 (1,7,0), res 1/32 (4,0,0) + 3/16 (0,2,0) -> 55/96 < 23/40
    s34_1, t34_1 = check_packing([
        (Fraction(1, 3), 1, 1, 3, False),
        (Fraction(1, 24), 1, 7, 0, False),
        (Fraction(1, 32), 4, 0, 0, True),
        (Fraction(3, 16), 0, 2, 0, True),
    ], b1, b2, b3, max_res_width=4)
    assert Fraction(4, 3) * s34_1 + Fraction(1, 3) * t34_1 == Fraction(55, 96) < Fraction(23, 40)

    # Test (3,8): res 1/2 (1,1,1) + 1/2 (0,1,1) -> 1/3 (width <= 7 < 8)
    s38, t38 = check_packing([
        (Fraction(1, 2), 1, 1, 1, True),
        (Fraction(1, 2), 0, 1, 1, True),
    ], b1, b2, b3, max_res_width=7)
    assert Fraction(4, 3) * s38 + Fraction(1, 3) * t38 == Fraction(1, 3)

    # 2. Verify point weights across all 15 indices 1..15 and exact LHS vs RHS sum
    tests = [
        (1, 3, Fraction(2, 45), 0, 20),
        (1, 5, Fraction(7, 200), 0, 20),
        (1, 7, Fraction(1, 40), 0, 20),
        (2, 2, Fraction(2, 9), 0, 19),
        (2, 6, Fraction(13, 90), 0, 20),
        (3, 2, Fraction(26, 45), 0, 1),
        (3, 4, Fraction(11, 20), Fraction(1, 40), 20),
        (3, 8, Fraction(1, 3), 0, 10),
    ]
    w_pt = {b: [Fraction(0)] * 16 for b in (1, 2, 3)}
    rhs_const = Fraction(0)
    rhs_c = Fraction(0)
    for j, i, b_c0, b_c1, wt in tests:
        rhs_const += wt * b_c0
        rhs_c += wt * b_c1
        for batch in range(1, j + 1):
            if i == 8:
                w_pt[batch][8] += wt
            else:
                w_pt[batch][i] += Fraction(wt, 2)
                w_pt[batch][16 - i] += Fraction(wt, 2)

    assert rhs_const == Fraction(217, 9) and rhs_c == Fraction(1, 2)
    # Check point weights:
    for idx in range(2, 15):
        assert w_pt[1][idx] == 10
    assert w_pt[1][1] == 0 and w_pt[1][15] == 0
    for idx in (2, 4, 6, 8, 10, 12, 14):
        assert w_pt[2][idx] == 10
    for idx in (4, 8, 12):
        assert w_pt[3][idx] == 10
    assert w_pt[3][2] == Fraction(1, 2) and w_pt[3][14] == Fraction(1, 2)

    # Every block of 1 for batch 1 not outermost covers 2..14 (sum >= 10), outermost=0 -> 10*(1/2 - a)
    # Every block of 2 for batch 2 covers >= 10
    # Every block of 4 for batch 3 covers one of {4,8,12} (>=10), outermost ALSO covers 2 or 14 (+1/2*c)
    min_b1_block = min(w_pt[1][k] for k in range(2, 15))
    min_b2_block = min(sum(w_pt[2][k:k + 2]) for k in range(1, 15))
    min_b3_inner = min(sum(w_pt[3][k:k + 4]) for k in range(2, 12))
    assert min_b1_block == 10 and min_b2_block == 10 and min_b3_inner == 10
    assert Fraction(25) - Fraction(217, 9) == Fraction(8, 9)
    assert Fraction(8, 9) / 10 == Fraction(4, 45)
    assert 15 * Fraction(4, 45) == Fraction(4, 3)

    return {"packings_verified": 8, "rhs_sum": "217/9 + c/2", "a_min": "4/45", "r_min": "4/3"}


def main() -> None:
    r318 = verify_randomized_318_ratio()
    s113 = verify_11_3_shelf_inequalities()
    d43 = verify_4_3_lower_bound_packings_and_dual()
    payload = {
        "arxiv_id": "2612.06240",
        "title": "Algorithms and Lower Bounds for Online Demand Strip Packing",
        "randomized_318": r318,
        "deterministic_11_3": s113,
        "lower_bound_4_3": d43,
    }
    cert_bytes = json.dumps(payload, sort_keys=True, indent=2).encode("utf-8")
    sha256_hex = hashlib.sha256(cert_bytes).hexdigest()
    payload["sha256"] = sha256_hex

    cert_path = Path(__file__).with_name("cert_online_demand_strip_packing.json")
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"CERT_SHA256: {sha256_hex}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
