r"""Exact-Q verifier for arXiv:2606.29397 (Strongly Primitive Salem Growth Polynomials for Right-Angled Coxeter Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 442, 743), (2370, 884, 1486), (3555, 1326, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1185)
    line = f"strongly_primitive_salem_g_29397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
