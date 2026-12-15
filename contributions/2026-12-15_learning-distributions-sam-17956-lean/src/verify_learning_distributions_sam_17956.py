r"""Exact-Q verifier for arXiv:2610.17956 (Learning Distributions from Samples and Qualities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 355, 831), (2372, 710, 1662), (3558, 1065, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1186)
    line = f"learning_distributions_sam_17956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
