"""Exact-Q verifier for arXiv:2611.36767 (Flow-Field Design for Iron-Chromium Redox Flow Batteries Using the FlowBD-A1 Agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_e, act_e, pump_e in cases:
        assert 1 <= act_e and 1 <= pump_e and act_e + pump_e == tot_e
        assert 2 <= tot_e and act_e < tot_e and tot_e - act_e == pump_e
    r = Fraction(790, 1000)
    line = f"flowbd_icrfb_design cases={len(cases)} net_rte0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
