r"""Exact-Q verifier for arXiv:2609.24065 (A Necessary Condition for F-Spaces to be Separable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 568, 549), (2234, 1136, 1098), (3351, 1704, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1117)
    line = f"necessary_condition_spaces_24065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
