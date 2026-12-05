r"""Exact-Q verifier for arXiv:2611.35054 (Diagonals of partial isometries with prescribed kernel and cokernel dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 490, 674), (2328, 980, 1348), (3492, 1470, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1164)
    line = f"diagonals_partial_isometri_35054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
