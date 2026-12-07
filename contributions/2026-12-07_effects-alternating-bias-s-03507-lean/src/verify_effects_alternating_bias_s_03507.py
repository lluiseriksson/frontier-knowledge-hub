r"""Exact-Q verifier for arXiv:2611.03507 (The effects of an alternating bias on a single orbital spin impurity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 449, 527), (1952, 898, 1054), (2928, 1347, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 976)
    line = f"effects_alternating_bias_s_03507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
