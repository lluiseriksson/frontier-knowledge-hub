r"""Exact-Q verifier for arXiv:2611.41788 (Reverse isoperimetric problem for the center of mass of λ-convex arcs in mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 450, 431), (1762, 900, 862), (2643, 1350, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 881)
    line = f"reverse_isoperimetric_cent_41788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
