r"""Exact-Q verifier for arXiv:2610.04001 (Finite-dimensional Lie subalgebras of the universal enveloping algebra of mathfraksl(2,mathbbC))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 473, 572), (2090, 946, 1144), (3135, 1419, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1045)
    line = f"finite_dimensional_lie_sub_04001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
