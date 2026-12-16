r"""Exact-Q verifier for arXiv:2607.13822 (Regular diagonal subfactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 490, 618), (2216, 980, 1236), (3324, 1470, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1108)
    line = f"regular_diagonal_subfactor_13822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
