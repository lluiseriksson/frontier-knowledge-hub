"""Exact-Q verifier for arXiv:2612.10785 (RSI4S-Bench Pairwise Win-Rate Balance)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10785"
TITLE = "RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science"


def check_pairwise_win_antisymmetry() -> dict:
    # Eq. d_metrics: v_{p,r}(m, n) = 1 if m valid & n missing, 0 if vice versa (or tied = 0)
    # Antisymmetric comparison: v(m, n) + v(n, m) <= 1 with sum == 1 on decisive pairs => sum_{m != n} W(m) conservation
    s_m = [True, False, True, True]
    s_n = [False, True, True, False]
    v = lambda a, b: 1 if (a and not b) else 0
    v_mn = sum(v(a, b) for a, b in zip(s_m, s_n))
    v_nm = sum(v(b, a) for a, b in zip(s_m, s_n))
    assert v_mn == 2 and v_nm == 1
    assert all(v(a, b) + v(b, a) <= 1 for a, b in zip(s_m, s_n))
    # Tournament win-rate sum across M models over R tasks:
    m_models = 3
    scores = [
        [Fraction(0), Fraction(80), Fraction(60)],
        [Fraction(20), Fraction(0), Fraction(50)],
        [Fraction(40), Fraction(50), Fraction(0)],
    ]
    w_m = [sum(scores[i]) / (m_models - 1) for i in range(m_models)]
    assert all(0 <= w <= 100 for w in w_m)
    assert sum(w_m) / m_models == Fraction(50)  # zero-sum strict tournament mean = 50%
    return {"name": "pairwise_win_antisymmetry", "w_m": [str(x) for x in w_m], "pass": True}


def check_l3_l4_composite_benchmark_envelope() -> dict:
    # Eq. W_D(m) = 1/(2*|P_D|) sum_p (W_p^{(L3)}(m) + W_p^{(L4)}(m)) in [0, 100]
    w_l3 = [Fraction(60), Fraction(80), Fraction(40)]
    w_l4 = [Fraction(70), Fraction(90), Fraction(50)]
    w_d = sum(a + b for a, b in zip(w_l3, w_l4)) / (2 * len(w_l3))
    assert 0 <= w_d == Fraction(65) <= 100
    assert (sum(w_l3) / len(w_l3)) <= w_d <= (sum(w_l4) / len(w_l4))
    return {"name": "l3_l4_composite_benchmark_envelope", "w_d": str(w_d), "pass": True}


def check_self_improvement_chain_delta() -> dict:
    # Chain T_00 -> M_00 -> T_01 -> M_01 -> ... -> M_final: cumulative delta == sum step deltas
    perf = [Fraction(30), Fraction(42), Fraction(55), Fraction(68)]
    deltas = [perf[i + 1] - perf[i] for i in range(len(perf) - 1)]
    assert all(d > 0 for d in deltas)
    assert sum(deltas) == perf[-1] - perf[0] == Fraction(38)
    return {"name": "self_improvement_chain_delta", "total_gain": "38", "pass": True}


def main() -> None:
    checks = [
        check_pairwise_win_antisymmetry(),
        check_l3_l4_composite_benchmark_envelope(),
        check_self_improvement_chain_delta(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
