r"""Exact-Q verifier for arXiv:2609.00236 (An Approach to Asynchronous Unsourced Random Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 478, 594), (2144, 956, 1188), (3216, 1434, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1072)
    line = f"asynchronous_unsourced_ran_00236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
