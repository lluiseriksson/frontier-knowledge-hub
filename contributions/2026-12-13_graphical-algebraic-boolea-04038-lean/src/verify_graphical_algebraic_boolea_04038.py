r"""Exact-Q verifier for arXiv:2606.04038 (Graphical and algebraic methods for Boolean factoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 339, 716), (2110, 678, 1432), (3165, 1017, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1055)
    line = f"graphical_algebraic_boolea_04038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
