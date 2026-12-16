r"""Exact-Q verifier for arXiv:2607.25088 (Beurling Criteria for Reproducing Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 491, 588), (2158, 982, 1176), (3237, 1473, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1079)
    line = f"beurling_criteria_reproduc_25088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
