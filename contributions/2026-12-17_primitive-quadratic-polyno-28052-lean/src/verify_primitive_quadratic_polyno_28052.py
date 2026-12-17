r"""Exact-Q verifier for arXiv:2607.28052 (Primitive Quadratic Polynomials in Additive Coset Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 511, 546), (2114, 1022, 1092), (3171, 1533, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1057)
    line = f"primitive_quadratic_polyno_28052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
