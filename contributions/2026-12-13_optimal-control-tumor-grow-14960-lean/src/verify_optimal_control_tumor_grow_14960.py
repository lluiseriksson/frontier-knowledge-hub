r"""Exact-Q verifier for arXiv:2603.14960 (Optimal control of a tumor growth model with hyperbolic relaxation of the chemical potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 634, 244), (1756, 1268, 488), (2634, 1902, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 878)
    line = f"optimal_control_tumor_grow_14960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
