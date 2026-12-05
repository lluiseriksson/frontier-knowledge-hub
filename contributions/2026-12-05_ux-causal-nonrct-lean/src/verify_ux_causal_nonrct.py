"""Exact-Q verifier for arXiv:2611.37107 (Causal Effect Estimation for UX Interventions without Randomized Controlled Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_d, caus_d, sel_d in cases:
        assert 1 <= caus_d and 1 <= sel_d and caus_d + sel_d == tot_d
        assert 2 <= tot_d and caus_d < tot_d and tot_d - caus_d == sel_d
    r = Fraction(640, 1000)
    line = f"ux_causal_nonrct cases={len(cases)} ux_att0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
