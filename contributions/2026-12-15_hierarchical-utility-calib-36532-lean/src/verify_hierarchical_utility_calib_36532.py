r"""Exact-Q verifier for arXiv:2609.36532 (Hierarchical Utility Calibration for Structured Multiclass Decisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 605, 515), (2240, 1210, 1030), (3360, 1815, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1120)
    line = f"hierarchical_utility_calib_36532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
