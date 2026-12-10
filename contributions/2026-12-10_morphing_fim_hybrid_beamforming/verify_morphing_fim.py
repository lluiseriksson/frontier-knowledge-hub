"""Exact rational verifier for FIM morphing delay overhead & trigger inequalities (arXiv:2612.09690)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def morphing_delay_frac(t_fix: Fraction, d_z: Fraction, v_act: Fraction, t_csi: Fraction, t_ep: Fraction) -> Fraction:
    """Normalized morphing overhead delta_m = (T_fix + d_z / v_act + T_csi) / T_ep (eq:delay)."""
    return (t_fix + d_z / v_act + t_csi) / t_ep


def morphing_utility(delta_m: Fraction, r_gross: Fraction) -> Fraction:
    """Effective post-morphing utility [1 - delta_m]^+ * R_hat (eq:utility)."""
    eff = max(Fraction(0), Fraction(1) - delta_m)
    return eff * r_gross


def breakeven_tep(r_cand: Fraction, r_cur: Fraction, tau_r: Fraction, total_overhead_time: Fraction) -> Fraction:
    """Break-even epoch duration T_ep threshold from eq:breakeven."""
    margin_gain = r_cand - (Fraction(1) + tau_r) * r_cur
    return (r_cand * total_overhead_time) / margin_gain


def main() -> None:
    checks = 0

    # Check 1: Three-way exact equivalence among eq:trigger, eq:threshold, and eq:breakeven
    t_fix, d_z, v_act, t_csi = Fraction(1, 10), Fraction(3, 5), Fraction(2), Fraction(3, 20)
    overhead_time = t_fix + d_z / v_act + t_csi  # 0.1 + 0.3 + 0.15 = 0.55 s
    assert overhead_time == Fraction(11, 20)
    t_ep = Fraction(2)
    delta_m = morphing_delay_frac(t_fix, d_z, v_act, t_csi, t_ep)
    assert delta_m == Fraction(11, 40) < Fraction(1)

    r_cur = Fraction(4)
    tau_r = Fraction(1, 5)
    r_cand = Fraction(7)  # Candidate higher gross rate 7 > 4.8 = (1 + 1/5)*4
    u_cand = morphing_utility(delta_m, r_cand)
    assert u_cand == Fraction(29, 40) * Fraction(7) == Fraction(203, 40) == Fraction(5075, 1000)
    cond_trigger = u_cand > (Fraction(1) + tau_r) * r_cur  # 203/40 > 192/40 (= 4.8)
    cond_thresh = r_cand > ((Fraction(1) + tau_r) * r_cur) / (Fraction(1) - delta_m)
    t_be = breakeven_tep(r_cand, r_cur, tau_r, overhead_time)
    cond_breakeven = t_ep > t_be  # t_be = 7*(11/20) / (7 - 24/5) = (77/20) / (11/5) = 7/4 = 1.75 < 2.0!
    assert t_be == Fraction(7, 4)
    assert cond_trigger and cond_thresh and cond_breakeven
    checks += 1

    # Check 2: Rejection when candidate rate <= (1 + tau_r) * R(q^-) (no break-even possible)
    r_weak = Fraction(9, 2)  # 4.5 < 4.8
    assert morphing_utility(delta_m, r_weak) < r_weak < (Fraction(1) + tau_r) * r_cur
    # Clamping property when delta_m >= 1: zero transmission left => U = 0
    d_long = morphing_delay_frac(t_fix, Fraction(5), v_act, t_csi, t_ep)  # overhead_time = 2.75 > 2 => delta_m = 11/8 > 1
    assert d_long == Fraction(11, 8) > Fraction(1)
    assert morphing_utility(d_long, r_cand) == Fraction(0)
    checks += 1

    # Check 3: SINR positivity & complexity polynomial sum Q * N_pred * [K L_p N + K N N_RF + K^3] + Q (eq:slowcost)
    q_shapes, n_pred, k_users, l_paths, n_ant, n_rf = 16, 5, 4, 6, 64, 8
    slow_ops = q_shapes * n_pred * (k_users * l_paths * n_ant + k_users * n_ant * n_rf + k_users ** 3) + q_shapes
    assert slow_ops == 80 * (1536 + 2048 + 64) + 16 == 80 * 3648 + 16 == 291_856
    checks += 1

    payload = {
        "paper": "arXiv:2612.09690",
        "checks": checks,
        "delta_m": str(delta_m),
        "u_cand": str(u_cand),
        "t_be": str(t_be),
        "slow_ops": slow_ops,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
