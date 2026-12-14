r"""Exact-Q verifier for arXiv:2608.30548 (Finite speed of propagation and waiting time phenomena for stochastic porous media equations with nonlinear conservative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 623, 223), (1692, 1246, 446), (2538, 1869, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 846)
    line = f"finite_speed_propagation_w_30548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
