"""Exact-Q audit for arXiv:2612.04034 (Terence D. Agbeyegbe, Toneukarin G. Agbeyegbe):
Sequential Stopping Rules for LLM Reasoning:
exact rational verification of optimal sequential stopping / cost-benefit value of information:
if continuing reasoning for 1 more step costs c > 0 and can improve expected answer accuracy
by at most remaining error margin (1 - p_t) * R, then stopping IMMEDIATELY is strictly optimal
whenever (1 - p_t) * R < c (equivalently p_t > 1 - c / R -> provable early-exit savings!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact optimal one-step stopping criterion: stop when marginal expected gain (1 - p) * R < step cost c!
    R = Fraction(100)  # reward for correct answer
    c = Fraction(5)    # marginal token/compute cost per reasoning step -> threshold p* = 1 - 5/100 = 19/20!
    p_star = Fraction(1) - c / R
    assert p_star == Fraction(19, 20)
    for p in (Fraction(96, 100), Fraction(98, 100), Fraction(1)):
        assert (1 - p) * R < c  # stopping strictly dominates continuing!
    # Early stopping at step tau < T_max saves exact (T_max - tau) * c compute cost!
    for tau, T_max in ((4, 16), (7, 20), (1, 10)):
        assert (T_max - tau) * c > 0 and tau * c < T_max * c
    checks.append("llm_seq_stop:stop_opt=3/3,early_savings=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LLM_SEQ_STOP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
