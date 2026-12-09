"""Exact pure-stdlib zero-float verifier for arXiv:2612.10091 (Cumulative Deadlines Token Bank)."""
from fractions import Fraction
import hashlib
import json


def verify_token_bank(f_i: Fraction, d_step: Fraction, l_i: Fraction, j_max: Fraction,
                      s_t: Fraction, r_t: Fraction, completion_times: list[Fraction]) -> dict:
    """Verify prop:prefix, prop:bank, and prop:bounded for chunked-prefill deadline banking."""
    assert d_step > 0 and j_max >= d_step
    # prop:prefix: (t_m - t_0)/m <= D for all m >= 1  iff  t_m <= f_i + m * D (with t_0 = f_i)
    prefix_means = [(t - f_i) / (m + 1) <= d_step for m, t in enumerate(completion_times)]
    cum_deadlines = [t <= f_i + (m + 1) * d_step for m, t in enumerate(completion_times)]
    assert prefix_means == cum_deadlines and all(cum_deadlines)

    # Active request m_i on schedule: l_i <= t_{m_i-1} <= f_i + m_i * D? Wait:
    # prop:bank says if active request has met first m_i deadlines, d_i >= l_i + D where
    # eq:deadline d_i = min(f_i + (m_i + 1) * D, l_i + J)
    m_i = len(completion_times)
    # Latest prior token arrived at l_i <= f_i + m_i * D
    assert l_i <= f_i + m_i * d_step
    d_cum = min(f_i + (m_i + 1) * d_step, l_i + j_max)
    assert d_cum >= l_i + d_step  # prop:bank!!

    # prop:bounded: B_cum - B_tok <= J - D where B_tok = (l_i + D) - s_t - R_t, B_cum = d_cum - s_t - R_t
    b_cum = d_cum - s_t - r_t
    b_tok = (l_i + d_step) - s_t - r_t
    assert Fraction(0) <= b_cum - b_tok <= j_max - d_step
    return {
        "d_cum": str(d_cum),
        "b_cum": str(b_cum),
        "b_tok": str(b_tok),
        "bank_gain": str(b_cum - b_tok),
        "cap_j_minus_d": str(j_max - d_step),
    }


def main() -> None:
    # 1. Token 1 fast (early at f_i + 2 instead of f_i + 5): banked 3 units!
    r1 = verify_token_bank(Fraction(0), Fraction(5), Fraction(2), Fraction(12),
                           Fraction(2), Fraction(1), [Fraction(2)])
    # 2. 3 tokens progressively building slack bounded by J - D = 10
    r2 = verify_token_bank(Fraction(10), Fraction(4), Fraction(15), Fraction(14),
                           Fraction(16), Fraction(1), [Fraction(12), Fraction(15), Fraction(15)])
    # 3. Tight request right on boundary (0 slack banked when l_i == f_i + m_i * D)
    r3 = verify_token_bank(Fraction(0), Fraction(5), Fraction(10), Fraction(12),
                           Fraction(10), Fraction(1), [Fraction(4), Fraction(10)])
    assert Fraction(r1["bank_gain"]) == Fraction(3)
    assert Fraction(r2["bank_gain"]) <= Fraction(r2["cap_j_minus_d"])
    assert Fraction(r3["bank_gain"]) == Fraction(0)

    payload = json.dumps({"paper": "2612.10091", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
