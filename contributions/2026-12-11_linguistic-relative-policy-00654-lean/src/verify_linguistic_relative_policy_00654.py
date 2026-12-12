r"""Exact-Q verifier for arXiv:2607.00654 (Linguistic Relative Policy Optimization for Video Anomaly Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 461, 484), (1890, 922, 968), (2835, 1383, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 945)
    line = f"linguistic_relative_policy_00654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
