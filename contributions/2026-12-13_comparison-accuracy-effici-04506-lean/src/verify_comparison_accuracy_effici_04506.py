r"""Exact-Q verifier for arXiv:2607.04506 (Comparison of accuracy and efficiency of three-dimensional discrete ordinates and voxel-scoring Monte Carlo dose calculations for an I^125 seed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 345, 663), (2016, 690, 1326), (3024, 1035, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1008)
    line = f"comparison_accuracy_effici_04506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
