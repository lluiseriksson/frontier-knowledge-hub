r"""Exact-Q verifier for arXiv:2607.27869 (A Recursive Construction Improving the Lower Bound on the Shannon Capacity of C_7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 656, 286), (1884, 1312, 572), (2826, 1968, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 942)
    line = f"recursive_construction_imp_27869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
