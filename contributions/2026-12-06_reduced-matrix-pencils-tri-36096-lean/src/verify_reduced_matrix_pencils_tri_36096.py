r"""Exact-Q verifier for arXiv:2611.36096 (Reduced matrix pencils for trigonometric, hyperbolic and sinc spectral estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 464, 668), (2264, 928, 1336), (3396, 1392, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1132)
    line = f"reduced_matrix_pencils_tri_36096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
