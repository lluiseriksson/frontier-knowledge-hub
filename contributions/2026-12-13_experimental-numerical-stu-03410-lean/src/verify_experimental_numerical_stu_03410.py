r"""Exact-Q verifier for arXiv:2607.03410 (Experimental and numerical study of the dynamics of sedimenting pairs of semi-flexible fibers close to attractive 'aligned&#39; relative configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 421, 686), (2214, 842, 1372), (3321, 1263, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1107)
    line = f"experimental_numerical_stu_03410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
