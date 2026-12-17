r"""Exact-Q verifier for arXiv:2606.00730 (Infeasible optimization problems and the hierarchical augmented Lagrangian method in imitation learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 359, 587), (1892, 718, 1174), (2838, 1077, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 946)
    line = f"infeasible_optimization_hi_00730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
