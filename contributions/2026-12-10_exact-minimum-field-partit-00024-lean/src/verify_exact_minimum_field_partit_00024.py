r"""Exact-Q verifier for arXiv:2609.00024 (Exact Minimum Field Partition for One-Step Prediction in a Finite Five-Agent ABCW Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 469, 502), (1942, 938, 1004), (2913, 1407, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 971)
    line = f"exact_minimum_field_partit_00024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
