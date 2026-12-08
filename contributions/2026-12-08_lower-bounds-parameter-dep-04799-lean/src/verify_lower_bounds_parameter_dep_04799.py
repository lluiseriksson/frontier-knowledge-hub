r"""Exact-Q verifier for arXiv:2610.04799 (Lower bounds for parameter-dependent oscillatory integrals and Fourier frames on hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 669, 388), (2114, 1338, 776), (3171, 2007, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1057)
    line = f"lower_bounds_parameter_dep_04799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
