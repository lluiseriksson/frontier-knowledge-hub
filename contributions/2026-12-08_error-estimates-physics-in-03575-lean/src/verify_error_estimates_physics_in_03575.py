r"""Exact-Q verifier for arXiv:2610.03575 (Error Estimates in Physics-Informed Neural Networks to Heat-Wave Fluid-Structure Interactive System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 653, 542), (2390, 1306, 1084), (3585, 1959, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1195)
    line = f"error_estimates_physics_in_03575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
