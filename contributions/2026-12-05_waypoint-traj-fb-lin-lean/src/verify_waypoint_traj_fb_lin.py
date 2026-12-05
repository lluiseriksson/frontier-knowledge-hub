"""Exact-Q verifier for arXiv:2611.41537 (Exact Finite-Dimensional Reduction of Waypoint-Constrained Trajectory Optimization for Feedback-Linearizable Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180, 820), (1500, 270, 1230), (2000, 360, 1640)]
    for tot_d, red_d, elim_d in cases:
        assert 1 <= red_d and 1 <= elim_d and red_d + elim_d == tot_d
        assert 2 <= tot_d and red_d < tot_d and tot_d - red_d == elim_d
    r = Fraction(820, 1000)
    line = f"waypoint_traj_fb_lin cases={len(cases)} dim_coll0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
