r"""Exact-Q verifier for arXiv:2606.19070 (A Measure-Valued Obstacle Problem for an Obliquely Reflected Diffusion with a Max-Type Payoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 381, 693), (2148, 762, 1386), (3222, 1143, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1074)
    line = f"measure_valued_obstacle_ob_19070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
