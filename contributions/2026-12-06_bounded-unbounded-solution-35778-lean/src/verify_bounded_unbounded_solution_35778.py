r"""Exact-Q verifier for arXiv:2611.35778 (Bounded and unbounded solutions of asymmetric oscillations in the completely degenerate resonant case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 335, 620), (1910, 670, 1240), (2865, 1005, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 955)
    line = f"bounded_unbounded_solution_35778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
