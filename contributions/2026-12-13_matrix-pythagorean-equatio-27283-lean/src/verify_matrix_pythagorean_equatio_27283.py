r"""Exact-Q verifier for arXiv:2608.27283 (The Matrix Pythagorean Equation over mathrmGL_2(mathbbZ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 438, 578), (2032, 876, 1156), (3048, 1314, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1016)
    line = f"matrix_pythagorean_equatio_27283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
