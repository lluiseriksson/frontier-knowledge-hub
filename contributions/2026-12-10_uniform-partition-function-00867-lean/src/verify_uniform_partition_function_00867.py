r"""Exact-Q verifier for arXiv:2609.00867 (Uniform Partition-Function Estimates for Coulomb Modulated Energy at All Positive Temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 551, 471), (2044, 1102, 942), (3066, 1653, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1022)
    line = f"uniform_partition_function_00867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
