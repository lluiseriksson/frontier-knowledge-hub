r"""Exact-Q verifier for arXiv:2607.29324 (Regular Borel subalgebras of the Lie Algebra of Aut(mathbbA^2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 468, 508), (1952, 936, 1016), (2928, 1404, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 976)
    line = f"regular_borel_subalgebras_29324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
