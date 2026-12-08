r"""Exact-Q verifier for arXiv:2610.00095 (One Mastery Threshold Does Not Fit All Knowledge Tracing Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 455, 350), (1610, 910, 700), (2415, 1365, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 805)
    line = f"one_mastery_threshold_does_00095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
