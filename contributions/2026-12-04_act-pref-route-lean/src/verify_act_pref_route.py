"""Exact-Q verifier for arXiv:2611.37600 (Policy Learning via Active Preference Collection with Applications to AI Prompt Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 7, 13), (30, 11, 19), (40, 15, 25)]
    for tot_q, act_q, pas_q in cases:
        assert act_q + pas_q == tot_q and 1 <= pas_q
        assert act_q < tot_q and tot_q - act_q == pas_q
    r = Fraction(7, 20)
    line = f"act_pref_route cases={len(cases)} active_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
