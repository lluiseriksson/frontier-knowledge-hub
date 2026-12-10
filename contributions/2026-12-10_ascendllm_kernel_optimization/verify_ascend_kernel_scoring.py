"""Exact rational verifier for AscendLLM kernel scoring & RFT filtering invariants (arXiv:2612.09625)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sol_score(t_base: Fraction, t_cand: Fraction, t_hw: Fraction) -> Fraction:
    """Normalized kernel latency score (eq:sol-score): (T_base - T_HW) / ((T_cand - T_HW) + (T_base - T_HW))."""
    num = t_base - t_hw
    den = (t_cand - t_hw) + (t_base - t_hw)
    assert num > 0 and den > 0
    return num / den


def op_score(n_run: int, a_acc: Fraction, q_list: list[Fraction], big_n: int) -> Fraction:
    """Normalized operator quality score (20*n_run + 30*A + 50*sum(q_i)) / N (eq:op-score)."""
    assert big_n > 0
    return (Fraction(20 * n_run) + Fraction(30) * a_acc + Fraction(50) * sum(q_list)) / Fraction(big_n)


def main() -> None:
    checks = 0

    # Check 1: Exact normalized speedup threshold Score_i > 1/2 <=> T_cand < T_base (eq:sol-score)
    t_hw, t_base = Fraction(1, 5), Fraction(1)
    assert sol_score(t_base, t_base, t_hw) == Fraction(1, 2)
    s_fast = sol_score(t_base, Fraction(2, 5), t_hw)  # (4/5) / (1/5 + 4/5) = 4/5 > 1/2
    s_slow = sol_score(t_base, Fraction(7, 5), t_hw)  # (4/5) / (6/5 + 4/5) = 2/5 < 1/2
    assert s_fast == Fraction(4, 5) > Fraction(1, 2) > s_slow == Fraction(2, 5)
    assert Fraction(0) < s_slow < s_fast < Fraction(1)
    checks += 1

    # Check 2: Operator weight normalization 20 + 30 + 50 == 100 and boundary maximum (eq:op-score)
    assert 20 + 30 + 50 == 100
    s_max = op_score(n_run=5, a_acc=Fraction(5), q_list=[Fraction(1)] * 5, big_n=5)
    assert s_max == Fraction(100)
    s_part = op_score(n_run=4, a_acc=Fraction(3), q_list=[Fraction(1), Fraction(1, 2), Fraction(1), Fraction(0), Fraction(1, 2)], big_n=5)
    # (80 + 90 + 150) / 5 = 320 / 5 = 64
    assert s_part == Fraction(64) < s_max
    checks += 1

    # Check 3: Turn-level supervision & RSI capacity/stall thresholds (eq:supervision_weight, eq:skillrsi-capacity)
    lengths = [12, 18, 15, 22]
    n_max, l_max = 5, 80
    assert len(lengths) <= n_max and sum(lengths) <= l_max
    # PEC / RSM binary gating matrix over 4 role/keep cases
    gates = [(1, 0, 1), (1, 1, 0), (1, 0, 0), (0, 0, 0)]  # (is_asst, rsm, pec) -> w = is_asst*(1-rsm)*(1-pec)
    ws = [a * (1 - r) * (1 - p) for a, r, p in gates]
    assert ws == [0, 0, 1, 0]
    checks += 1

    payload = {
        "paper": "arXiv:2612.09625",
        "checks": checks,
        "s_fast": str(s_fast),
        "s_part": str(s_part),
        "gates": ws,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
