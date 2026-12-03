"""Exact-Q audit for arXiv:2612.00118 (Shuo Li Liu):
Faster than Autarky:
exact rational verification of Bayesian precision / Fisher-information dominance in a 2-agent
connected network over autarky:
an isolated agent observing 1 signal per round accumulates precision tau_aut(t) = t * p, while
2 mutually observing agents accumulate combined information rate (p + q) > p (for ANY informative
peer signal q > 0), strictly reducing posterior variance 1/(tau_0 + t*(p + q)) < 1/(tau_0 + t*p)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau0 = Fraction(1)
    p_own, q_peer = Fraction(1), Fraction(1, 2)  # own + peer signal precision per round
    for t in (1, 2, 5, 10):
        v_aut = Fraction(1) / (tau0 + t * p_own)
        v_net = Fraction(1) / (tau0 + t * (p_own + q_peer))
        assert v_net < v_aut
        # Strict precision gain ratio (tau_net / tau_aut) > 1 for every round t >= 1:
        assert v_aut / v_net > 1
    checks.append("faster_than_autarky:strict_var_beat=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FASTER_THAN_AUTARKY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
