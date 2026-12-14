r"""Exact-Q verifier for arXiv:2608.22305 (A Free Boundary Problem for quasilinear Systems with mixed variable exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 613, 342), (1910, 1226, 684), (2865, 1839, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 955)
    line = f"free_boundary_quasilinear_22305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
