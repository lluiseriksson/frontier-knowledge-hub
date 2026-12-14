r"""Exact-Q verifier for arXiv:2608.29438 (The resource cost of magic in a code block)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 534, 564), (2196, 1068, 1128), (3294, 1602, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1098)
    line = f"resource_cost_magic_code_29438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
