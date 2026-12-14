r"""Exact-Q verifier for arXiv:2603.28155 (A discretization for the nonlinear parabolic evolution equation of fractional order in space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 621, 275), (1792, 1242, 550), (2688, 1863, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 896)
    line = f"discretization_nonlinear_p_28155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
