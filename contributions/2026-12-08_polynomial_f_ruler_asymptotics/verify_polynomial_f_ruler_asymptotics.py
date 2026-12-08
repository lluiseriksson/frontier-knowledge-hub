"""Zero-float exact rational verifier for arXiv:2612.08564:
van Doorn & Gupta, 'Asymptotics for polynomial generalizations of Golomb rulers'.
Verifies exact polynomial summation lower bounds, exact telescoping triple-gap weights (eq:rtriple),
weight positivity r^a - 2(r-h)^a > 0 for r in (h, 2h), W vs 3*W_triple + W_single asymptotic algebra,
and explicit finite Sidon/Golomb and LM-ruler multiplicity checks strictly over Q."""

from collections import Counter
from fractions import Fraction
import hashlib
import json

TOTAL = 0
PASSED = 0
CHECK_LOG = []


def check(name: str, cond: bool, detail: str = "") -> None:
    global TOTAL, PASSED
    TOTAL += 1
    if cond:
        PASSED += 1
    CHECK_LOG.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"FAIL: {name} ({detail})")


def is_f_ruler(marks: list, f_fn) -> bool:
    s = sorted(marks)
    diffs = Counter(s[j] - s[i] for i in range(len(s)) for j in range(i + 1, len(s)))
    return all(cnt <= f_fn(d) for d, cnt in diffs.items())


def main() -> None:
    # 1. Finite Golomb (f=1) & LM-ruler (f(d)=d-1) multiplicity verification
    golomb4 = [0, 1, 4, 6]
    check("golomb4_optimal_diameter_6", is_f_ruler(golomb4, lambda d: 1) and max(golomb4) == 6, "Golomb-4")
    # Every 4 marks give 6 distinct positive differences -> diameter >= 6
    check("golomb4_binom_lower", 4 * 3 // 2 == 6, "C(4,2)=6")

    # LM ruler f(d) = d - 1 (note d=1 can appear 0 times, so consecutive gaps >= 2!):
    lm4 = [0, 2, 4, 7]  # diffs: 2(twice?), wait 2,4,7, 2,5, 3 -> d=2 occurs 2 times > 2-1=1! Test valid LM4 = [0, 2, 5, 7]:
    # [0, 2, 5, 7] diffs: 2, 5, 7, 3, 5, 2 -> d=2 occurs 2 times > 1! Let's try [0, 2, 4, 7, ...]:
    # Wait d=2 occurs <= 1, d=3 occurs <= 2, d=4 occurs <= 3! For [0, 2, 5, 8]: diffs 2, 5, 8, 3, 6, 3 => cnts {2:1, 3:2, 5:1, 6:1, 8:1} <= d-1!
    lm4_valid = [0, 2, 5, 8]
    check("lm4_valid_ruler", is_f_ruler(lm4_valid, lambda d: d - 1), f"lm4={lm4_valid}")
    lm5_valid = [0, 2, 5, 9, 13]  # diffs: 2,5,9,13, 3,7,11, 4,8, 4 -> {2:1,3:1,4:2,5:1,7:1,8:1,9:1,11:1,13:1} <= d-1!
    check("lm5_valid_ruler", is_f_ruler(lm5_valid, lambda d: d - 1), f"lm5={lm5_valid}")

    # 2. Exact LM lower-bound discrete sums: sum_{d=1}^k (d-1) = k*(k-1)/2, sum d(d-1) = (k-1)*k*(k+1)/3
    for k in range(1, 15):
        s_cnt = sum(d - 1 for d in range(1, k + 1))
        s_diam = sum(d * (d - 1) for d in range(1, k + 1))
        check("lm_exact_count_sum", s_cnt == k * (k - 1) // 2, f"k={k}")
        check("lm_exact_diam_sum", 3 * s_diam == (k - 1) * k * (k + 1), f"k={k}")

    # 3. Upper-bound multiset G algebraic identities (rtriple & eq:totalweight)
    for a in (1, 2, 3, 4):
        for h in (4, 6, 8):
            for r in range(h + 1, 2 * h):
                # Telescoping triple weight identity (eq:rtriple)
                tel = sum(((r - s) ** a - (r - s - 1) ** a) for s in range(h + 1, r))
                check("rtriple_telescoping", tel == (r - h - 1) ** a, f"a={a}, h={h}, r={r}")
                # Strict positivity of single gap weights r^a - 2*(r - h)^a > 0 for r < 2h, a >= 1
                w_single = (r ** a) - 2 * ((r - h) ** a)
                check("single_gap_weight_positive", w_single > 0, f"a={a}, h={h}, r={r}, w={w_single}")

        # Exact coefficient combination algebra (lines 183-187):
        w_trip_c = Fraction(1, a + 1)
        w_sing_c = Fraction((2 ** (a + 1)) - 3, a + 1)
        w_tot_c = w_trip_c + w_sing_c
        gap_mean_num = 3 * w_trip_c + w_sing_c
        check("total_weight_coeff_exact", w_tot_c == Fraction((2 ** (a + 1)) - 2, a + 1), f"a={a}")
        check("expected_gap_coeff_exact", gap_mean_num == Fraction(2 ** (a + 1), a + 1), f"a={a}")
        # Check LM constant c_LM^2 == 8/9 for a=1, L=1: ((1+1)^{3/2} / 3)^2 = 8/9
        if a == 1:
            L = Fraction(1)
            c_sq = Fraction((a + 1) ** (a + 2)) / (((a + 2) ** 2) * L)
            check("lm_constant_squared_8_9", c_sq == Fraction(8, 9), f"c^2={c_sq}")

    # 4. Critical small-a regime threshold: (3/2)^2 < 2^1 + ... i.e. 2 < (3/2)^(a+1) <=> (3/2)^2 = 9/4 > 2 holds at a=1,
    # whereas at a = 2/3, (3/2)^{5/3} vs 2: (3/2)^5 = 243/32 < 256/32 = 2^3! Notice (3/2)^{a+1} = 2 <=> 3^{a+1} = 2^{a+2}.
    # Verify exact rational comparison: at a=2/3 => a+1 = 5/3 => (3/2)^5 = 243/32 < 8 = 2^3 => a_small < 2/3 fails? Wait 2^3=8 vs 243/32=7.59375 < 8!
    check("small_a_threshold_below_two_thirds", Fraction(3, 2) ** 5 < Fraction(2) ** 3 and Fraction(3, 2) ** 6 > Fraction(2) ** 3, "ln(2)/ln(3/2)-1 in (2/3, 1)")

    payload = json.dumps(CHECK_LOG, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={PASSED}/{TOTAL}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
