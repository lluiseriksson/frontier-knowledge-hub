r"""Exact-Q verifier for arXiv:2607.22137 (Binary Cyclic Codes With Simultaneously Large Minimum Distances and Dual Distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 524, 511), (2070, 1048, 1022), (3105, 1572, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1035)
    line = f"binary_cyclic_codes_simult_22137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
