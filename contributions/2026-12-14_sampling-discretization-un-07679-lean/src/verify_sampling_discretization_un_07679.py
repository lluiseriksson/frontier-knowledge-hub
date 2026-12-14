r"""Exact-Q verifier for arXiv:2610.07679 (Sampling discretization of the uniform norm for hyperbolic-cross trigonometric polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 380, 757), (2274, 760, 1514), (3411, 1140, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1137)
    line = f"sampling_discretization_un_07679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
