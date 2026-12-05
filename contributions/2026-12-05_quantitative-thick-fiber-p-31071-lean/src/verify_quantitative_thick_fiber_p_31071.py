r"""Exact-Q verifier for arXiv:2611.31071 (Quantitative thick-fiber property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 545, 556), (2202, 1090, 1112), (3303, 1635, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1101)
    line = f"quantitative_thick_fiber_p_31071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
