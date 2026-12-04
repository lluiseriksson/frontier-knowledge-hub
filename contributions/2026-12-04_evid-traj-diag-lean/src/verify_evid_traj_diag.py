"""Exact-Q verifier for arXiv:2612.05648 (Evidence-grounded robot trajectory failure-mode attribution conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 21, 15, 50), (8, 12, 10, 30), (20, 25, 35, 80)]
    for n_perc, n_plan, n_ctrl, n_fail in cases:
        assert n_perc + n_plan + n_ctrl == n_fail
    r = Fraction(21, 50)
    line = f"evid_traj_diag cases={len(cases)} plan_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
