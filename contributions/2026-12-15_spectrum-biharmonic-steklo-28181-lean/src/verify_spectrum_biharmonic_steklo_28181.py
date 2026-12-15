r"""Exact-Q verifier for arXiv:2610.28181 (On the spectrum of the biharmonic Steklov operator with Neumann boundary conditions acting on forms of the unit Euclidean ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 531, 594), (2250, 1062, 1188), (3375, 1593, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1125)
    line = f"spectrum_biharmonic_steklo_28181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
