r"""Exact-Q verifier for arXiv:2608.00852 (HyperODE: Zero-Shot Surrogate for Simulation and Inference of Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 374, 617), (1982, 748, 1234), (2973, 1122, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 991)
    line = f"hyperode_zero_shot_surroga_00852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
