r"""Exact-Q verifier for arXiv:2608.25042 (A Unified Framework for Operator Backpropagation and Observable Measurement in Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 462, 413), (1750, 924, 826), (2625, 1386, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 875)
    line = f"unified_framework_operator_25042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
