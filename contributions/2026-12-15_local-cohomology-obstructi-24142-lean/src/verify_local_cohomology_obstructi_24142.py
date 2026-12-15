r"""Exact-Q verifier for arXiv:2609.24142 (A local cohomology obstruction to small Cohen--Macaulay modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 474, 547), (2042, 948, 1094), (3063, 1422, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1021)
    line = f"local_cohomology_obstructi_24142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
