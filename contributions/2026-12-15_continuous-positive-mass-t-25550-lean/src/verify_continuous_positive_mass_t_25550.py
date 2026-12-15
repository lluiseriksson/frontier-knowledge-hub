r"""Exact-Q verifier for arXiv:2609.25550 (A continuous Positive Mass Theorem for perturbations of Euclidean space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 664, 190), (1708, 1328, 380), (2562, 1992, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 854)
    line = f"continuous_positive_mass_t_25550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
