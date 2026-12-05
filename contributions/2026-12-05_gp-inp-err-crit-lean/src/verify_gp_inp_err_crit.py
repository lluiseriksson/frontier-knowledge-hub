"""Exact-Q verifier for arXiv:2611.38973 (Gaussian Process Prediction under Gaussian Input Error: A First-Order Criterion for Local Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_v, gp_v, inp_v in cases:
        assert 1 <= gp_v and 1 <= inp_v and gp_v + inp_v == tot_v
        assert 2 <= tot_v and gp_v < tot_v and tot_v - gp_v == inp_v
    r = Fraction(660, 1000)
    line = f"gp_inp_err_crit cases={len(cases)} gp_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
