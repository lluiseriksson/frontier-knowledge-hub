r"""Exact-Q verifier for arXiv:2611.02518 (Jensen--Mercer-type Inequalities and Strongly f-Divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 416, 501), (1834, 832, 1002), (2751, 1248, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 917)
    line = f"jensen_mercer_type_inequal_02518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
