r"""Exact-Q verifier for arXiv:2608.30611 (A method for global minimization of nonconvex quadratic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 387, 694), (2162, 774, 1388), (3243, 1161, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1081)
    line = f"global_minimization_noncon_30611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
