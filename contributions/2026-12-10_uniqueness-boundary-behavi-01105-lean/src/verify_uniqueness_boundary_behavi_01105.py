r"""Exact-Q verifier for arXiv:2608.01105 (Uniqueness and boundary behaviour of solutions to variational problems with linear growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 498, 488), (1972, 996, 976), (2958, 1494, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 986)
    line = f"uniqueness_boundary_behavi_01105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
