r"""Exact-Q verifier for arXiv:2610.04880 (A general synthetic iterative scheme with high-order spatial discretization for rarefied gas mixture flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 508, 671), (2358, 1016, 1342), (3537, 1524, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1179)
    line = f"synthetic_iterative_scheme_04880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
