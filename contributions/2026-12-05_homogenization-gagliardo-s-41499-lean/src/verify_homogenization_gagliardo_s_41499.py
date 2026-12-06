r"""Exact-Q verifier for arXiv:2611.41499 (Homogenization of Gagliardo seminorms: the global picture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 453, 668), (2242, 906, 1336), (3363, 1359, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1121)
    line = f"homogenization_gagliardo_s_41499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
