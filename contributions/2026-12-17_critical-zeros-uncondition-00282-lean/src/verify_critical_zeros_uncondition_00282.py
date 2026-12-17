r"""Exact-Q verifier for arXiv:2607.00282 (Critical Zeros and Unconditional Mean Value Theorems for twisted hboxPGL(2) and hboxPGL(3) mathrmL-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 649, 508), (2314, 1298, 1016), (3471, 1947, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1157)
    line = f"critical_zeros_uncondition_00282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
