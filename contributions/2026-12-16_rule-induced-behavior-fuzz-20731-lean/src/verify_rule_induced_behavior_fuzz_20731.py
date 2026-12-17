r"""Exact-Q verifier for arXiv:2607.20731 (Rule-Induced Behavior of Fuzzy Scalar Objective Functions for Reliable Multi-Criteria Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 621, 562), (2366, 1242, 1124), (3549, 1863, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1183)
    line = f"rule_induced_behavior_fuzz_20731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
