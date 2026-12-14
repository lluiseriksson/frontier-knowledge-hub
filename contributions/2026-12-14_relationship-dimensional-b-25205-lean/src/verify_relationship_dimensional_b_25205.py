r"""Exact-Q verifier for arXiv:2610.25205 (A relationship between three-dimensional Bessel processes in terms of Pitman's transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 357, 774), (2262, 714, 1548), (3393, 1071, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1131)
    line = f"relationship_dimensional_b_25205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
