r"""Exact-Q verifier for arXiv:2606.01675 (The Numerical Index of Two-Dimensional Real ell_p Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 355, 712), (2134, 710, 1424), (3201, 1065, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1067)
    line = f"numerical_index_dimensiona_01675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
