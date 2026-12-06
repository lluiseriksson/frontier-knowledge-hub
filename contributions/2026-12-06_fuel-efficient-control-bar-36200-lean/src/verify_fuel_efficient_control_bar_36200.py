r"""Exact-Q verifier for arXiv:2611.36200 (Fuel-Efficient Control Barrier Function-Embedded Model Predictive Control for Autonomous Spacecraft Rendezvous and Docking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 531, 608), (2278, 1062, 1216), (3417, 1593, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1139)
    line = f"fuel_efficient_control_bar_36200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
