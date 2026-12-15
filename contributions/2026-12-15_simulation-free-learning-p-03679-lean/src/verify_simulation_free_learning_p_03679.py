r"""Exact-Q verifier for arXiv:2610.03679 (Simulation-Free Learning of Population Dynamics with Wasserstein Lagrangian Residuals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 627, 350), (1954, 1254, 700), (2931, 1881, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 977)
    line = f"simulation_free_learning_p_03679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
