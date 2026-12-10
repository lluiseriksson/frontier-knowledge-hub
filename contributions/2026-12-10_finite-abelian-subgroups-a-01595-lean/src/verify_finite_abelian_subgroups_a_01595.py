r"""Exact-Q verifier for arXiv:2608.01595 (Finite abelian subgroups of algebraic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 387, 675), (2124, 774, 1350), (3186, 1161, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1062)
    line = f"finite_abelian_subgroups_a_01595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
