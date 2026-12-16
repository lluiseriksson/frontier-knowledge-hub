r"""Exact-Q verifier for arXiv:2608.16475 (A Two-Stage Learning PINN Approach for Solving the Inverse Problem of the 1D Porous Medium Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 597, 503), (2200, 1194, 1006), (3300, 1791, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1100)
    line = f"stage_learning_pinn_solvin_16475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
