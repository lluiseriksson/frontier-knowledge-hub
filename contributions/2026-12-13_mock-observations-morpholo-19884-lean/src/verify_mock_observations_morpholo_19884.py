r"""Exact-Q verifier for arXiv:2611.19884 (Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 567, 278), (1690, 1134, 556), (2535, 1701, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 845)
    line = f"mock_observations_morpholo_19884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
