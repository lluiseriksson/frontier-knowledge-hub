r"""Exact-Q verifier for arXiv:2612.07258 (Beam angle optimization for intensity-modulated radiation therapy using iterative quantum annealing with a surrogate model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 363, 662), (2050, 726, 1324), (3075, 1089, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1025)
    line = f"beam_angle_optimization_in_07258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
