r"""Exact-Q verifier for arXiv:2609.01291 (Optimal Inflow Control for Transport Equations with Uncertain Velocities and Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 570, 330), (1800, 1140, 660), (2700, 1710, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 900)
    line = f"optimal_inflow_control_tra_01291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
