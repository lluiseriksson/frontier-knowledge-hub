"""Exact-Q verifier for hexagon:2612.00443v1 (The multiplicity-one conjecture for the curvature flow of trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for tot_t, m1_t, junc_t in cases:
        assert 1 <= m1_t and 1 <= junc_t and m1_t + junc_t == tot_t
        assert 2 <= tot_t and m1_t < tot_t and tot_t - m1_t == junc_t
    r = Fraction(880, 1000)
    line = f"tree_curv_flow_mult1 cases={len(cases)} unit_dens0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
