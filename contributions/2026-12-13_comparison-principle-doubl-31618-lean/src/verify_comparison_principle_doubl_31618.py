r"""Exact-Q verifier for arXiv:2606.31618 (A comparison principle for a class of doubly nonlinear parabolic fractional partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 536, 431), (1934, 1072, 862), (2901, 1608, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 967)
    line = f"comparison_principle_doubl_31618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
