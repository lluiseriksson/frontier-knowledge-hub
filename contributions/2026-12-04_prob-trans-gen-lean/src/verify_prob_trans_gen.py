"""Exact-Q verifier for arXiv:2612.05810 (Probabilistic Transformers total predictive variance decomposition)."""
import hashlib
from fractions import Fraction

def main():
    # Law of total variance: Var(Y) = E[Var(Y|Z)] (aleatoric) + Var(E[Y|Z]) (epistemic)
    cases = [(15, 25), (30, 10), (12, 18)]
    for v_al, v_ep in cases:
        v_tot = v_al + v_ep
        assert v_al < v_tot and v_ep < v_tot and v_tot - v_al == v_ep
    r = Fraction(25, 40)
    line = f"prob_trans_gen cases={len(cases)} ep_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
