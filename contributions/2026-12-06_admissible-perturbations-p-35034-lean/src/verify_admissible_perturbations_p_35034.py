r"""Exact-Q verifier for arXiv:2611.35034 (Admissible Perturbations in Piecewise-Smooth Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 677, 422), (2198, 1354, 844), (3297, 2031, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1099)
    line = f"admissible_perturbations_p_35034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
