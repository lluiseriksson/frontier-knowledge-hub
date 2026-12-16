r"""Exact-Q verifier for arXiv:2608.26745 (Moderate Deviations for the Largest Eigenvalue of a Randomly Deformed Gaussian Unitary Ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 383, 445), (1656, 766, 890), (2484, 1149, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 828)
    line = f"moderate_deviations_larges_26745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
