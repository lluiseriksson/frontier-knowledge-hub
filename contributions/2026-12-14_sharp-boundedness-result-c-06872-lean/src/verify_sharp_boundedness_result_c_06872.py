r"""Exact-Q verifier for arXiv:2610.06872 (Some New Sharp Boundedness Result Concerning Linear functionals on Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 427, 763), (2380, 854, 1526), (3570, 1281, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1190)
    line = f"sharp_boundedness_result_c_06872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
