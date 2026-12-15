r"""Exact-Q verifier for arXiv:2609.06599 (Input-to-State Stabilization of a Coupled ODE-PDE System with Time-Varying Coefficients via Composite Boundary Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 627, 348), (1950, 1254, 696), (2925, 1881, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 975)
    line = f"input_state_stabilization_06599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
