"""Exact-Q audit for arXiv:2612.02016 (Jacob Spertus, Bruno Remillard, Yunhong Lyu, Bouchra Nasri):
Model-assisted betting for multistream sequential change-point detection and localization:
exact rational verification of the spending-process wealth-martingale invariant:
allocating probability weights w_1, ..., w_K >= 0 (sum w_k == 1) across K data streams with
per-stream e-factors E_k (E_0[E_k] <= 1) yields combined wealth multiplier M_t = sum w_k * E_k
satisfying E_0[M_t] == sum w_k * E_0[E_k] <= sum w_k == 1 (preserving the test supermartingale
property while concentrating weight w_k* on the anomalous stream to slash detection delay!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact multistream spending-process supermartingale preservation & focused-bet speedup:
    # K = 4 streams: uniform allocation w_unif = [1/4]*4 vs model-assisted focused w_focus = [7/10, 1/10, 1/10, 1/10]:
    w_unif = [Fraction(1, 4)] * 4
    w_focus = [Fraction(7, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)]
    assert sum(w_unif) == sum(w_focus) == 1
    # Under H0 (all E_k == 1): both give expected multiplier == 1!
    assert sum(w * 1 for w in w_unif) == sum(w * 1 for w in w_focus) == 1
    # Under H1 on stream 0 (E = [5, 1, 1, 1]): focused spending yields strictly faster wealth growth!
    E_alt = [Fraction(5), Fraction(1), Fraction(1), Fraction(1)]
    m_unif = sum(w * e for w, e in zip(w_unif, E_alt))    # 2
    m_focus = sum(w * e for w, e in zip(w_focus, E_alt))  # 19/5 = 3.8 > 2!
    assert m_focus == Fraction(19, 5) > Fraction(2) == m_unif
    checks.append("betting_changepoint:h0_martingale=True,focused_gain=19/5>2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BETTING_CHANGEPOINT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
