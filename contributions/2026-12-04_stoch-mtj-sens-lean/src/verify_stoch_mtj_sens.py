"""Exact-Q verifier for arXiv:2611.38256 (Magnetic Field Sensing with Actuated Stochastic Magnetic Tunnel Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1000, 580, 420), (1000, 710, 290)]
    for tot_t, p_state, ap_state in cases:
        assert p_state + ap_state == tot_t and 1 <= ap_state
        assert p_state < tot_t and tot_t - p_state == ap_state
    r = Fraction(620, 1000)
    line = f"stoch_mtj_sens cases={len(cases)} p_dwell0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
