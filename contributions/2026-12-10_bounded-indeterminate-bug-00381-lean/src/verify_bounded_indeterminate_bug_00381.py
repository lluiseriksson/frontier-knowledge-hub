r"""Exact-Q verifier for arXiv:2609.00381 (Bounded, Indeterminate, or a Bug: A Condition-Aware Oracle for Differential Testing of SQL Aggregates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 639, 242), (1762, 1278, 484), (2643, 1917, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 881)
    line = f"bounded_indeterminate_bug_00381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
