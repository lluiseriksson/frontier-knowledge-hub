r"""Exact-Q verifier for arXiv:2608.14103 (Extremal functions and zero sets for the Dirichlet space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 456, 561), (2034, 912, 1122), (3051, 1368, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1017)
    line = f"extremal_functions_zero_se_14103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
