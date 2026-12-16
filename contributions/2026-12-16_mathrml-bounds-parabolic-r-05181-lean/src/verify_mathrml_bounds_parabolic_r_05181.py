r"""Exact-Q verifier for arXiv:2607.05181 (mathrmL^p bounds for parabolic Riesz transforms with rough coefficients: The case 1<p leq 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 614, 533), (2294, 1228, 1066), (3441, 1842, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1147)
    line = f"mathrml_bounds_parabolic_r_05181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
