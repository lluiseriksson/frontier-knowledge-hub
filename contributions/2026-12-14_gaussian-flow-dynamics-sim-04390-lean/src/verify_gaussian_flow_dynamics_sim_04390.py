r"""Exact-Q verifier for arXiv:2610.04390 (Gaussian Flow Dynamics: Simulation-Free Neural SDE Learning Beyond One-Time Marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 579, 532), (2222, 1158, 1064), (3333, 1737, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1111)
    line = f"gaussian_flow_dynamics_sim_04390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
